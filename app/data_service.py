import pandas as pd


# Import csv files and clean data
def load_file_and_make_monthly(path, date_column, value_column):
    df = pd.read_csv(path)

    # Convert date column to date format
    df[date_column] = pd.to_datetime(df[date_column])

    # Aggregate the data frame for better visualization and readability
    monthly_df = (
        df.set_index(date_column)
        .resample('MS')[value_column]
        .sum()
        .reset_index()
    )

    return monthly_df


# Returns the cleaned and aggregated date from the historical_hours.csv
def load_monthly_hours():
    return load_file_and_make_monthly(path='./data/historical_hours.csv', date_column='date', value_column='hours')


# Returns the cleaned and aggregated date from the demands.csv
def load_monthly_demands():
    # Refactor from timestamp to date for consistency
    demands = (load_file_and_make_monthly(path='./data/demands.csv', date_column='timestamp', value_column='quantity')
               .rename(columns={'timestamp': 'date'}))

    return demands


# Generate the 5-year prediction df by first finding the difference of between each data point, then the mean
# Chose this method as it made the most sense to me due to the restraints (simple app, small libraries)
def five_year_prediction(df, column):
    total_months = 60

    # Find average of values
    avg_diff = df[column].diff().mean()

    # Get last value and date from the data
    last_value = df[column].iloc[-1]
    last_date = df['date'].max()

    # Create 5 year range
    future_dates = pd.date_range(
        start=last_date + pd.DateOffset(months=1),
        periods=total_months,
        freq='MS'
    )

    # Create the new data frame
    prediction_df = pd.DataFrame({
        'date': future_dates,
    })

    # Calculate the future values based on the avg_diff
    prediction_df[column] = [
        last_value + (avg_diff * (i + 1))
        for i in range(total_months)
    ]

    return prediction_df
