import plotly.express as px
import plotly.io as pio


def create_plot(df, x_column, y_column, title, y_axis_title, show_plot):
    # Create the figure with plotly express
    fig = px.scatter(
        df,
        x=x_column,
        y=y_column,
        title=title
    )

    # Update x,y chart titles/labels
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title=y_axis_title,
    )

    if show_plot:
        fig.show()

    return fig


def plot_to_json(fig):
    return pio.to_json(fig)
