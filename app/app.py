import json
from app import data_service
from app import chart

from cachetools import cached, TTLCache
from fastapi import FastAPI
from datetime import date
from typing import Optional

app = FastAPI()


@app.get("/api/health")
def health_api():
    return {"status": "ok"}


# Helper function to reduce redundancy
# Cache results for efficiency
@cached(cache=TTLCache(maxsize=120, ttl=600))
def filtered_chart(is_hours, title, y_label, is_prediction, start_date, end_date, value_column, show_plot):
    if is_hours:
        df = data_service.load_monthly_hours()
    else:
        df = data_service.load_monthly_demands()

    # Convert the historical data to the predicted data
    if is_prediction:
        df = data_service.five_year_prediction(df, value_column)

    # Filter the data frame by start_date and end_date
    if start_date:
        df = df[df['date'].dt.date >= start_date]
    if end_date:
        df = df[df['date'].dt.date <= end_date]

    # Create the scatter plot chart and convert to JSON
    fig = chart.create_plot(df, 'date', value_column, title, y_label, show_plot)

    return json.loads(chart.plot_to_json(fig))


@app.get("/api/hours/historical")
def historical_hours(start_date: Optional[date] = None, end_date: Optional[date] = None, show_plot: Optional[bool] = None):
    return filtered_chart(True, 'Historical Hours', 'Hours', False, start_date, end_date, 'hours', show_plot)


@app.get("/api/hours/predicted")
def predicted_hours(start_date: Optional[date] = None, end_date: Optional[date] = None, show_plot: Optional[bool] = None):
    return filtered_chart(True, 'Predicted Hours', 'Hours', True, start_date, end_date, 'hours', show_plot)


@app.get("/api/demands/historical")
def historical_demands(start_date: Optional[date] = None, end_date: Optional[date] = None, show_plot: Optional[bool] = None):
    return filtered_chart(False, 'Historical Demands', 'Quantity', False, start_date, end_date, 'quantity', show_plot)


@app.get("/api/demands/predicted")
def predicted_demands(start_date: Optional[date] = None, end_date: Optional[date] = None, show_plot: Optional[bool] = None):
    return filtered_chart(False, 'Predicted Demands', 'Quantity', True, start_date, end_date, 'quantity', show_plot)
