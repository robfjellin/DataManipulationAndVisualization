# Data manipulation and visualization
![Screenshot of /docs](./docs/site.png)

# Purpose
The purpose of this project is to read a `.csv` file and ingest/manipulate the data using Pandas, then plotting said data and returning it as a JSON with FastAPI

## Installation & Setup
This project utilizes uv for the environment management

### Prerequisites
* Python 3.10+
* [uv](https://github.com/astral-sh/uv) installed

### Dependencies
* **FastAPI**: Lightweight, high performance framework for building APIs with Python.
* **Uvicorn**: Used for running the FastAPI app.
* **Pandas**: Used for loading, cleaning, and manipulating the data.
* **Plotly**: Used for creating interactive scatter plots to visualize the data.
* **Cachetools**: Used for caching and reducing redundant calculations.

#### Dev Dependencies
* **Httpx**: Make async HTTP requests for testing the API
* **Pytest**: Framework for writing and running the test suite.

### Steps
1. **Clone the repo**
2. **Install dependencies using** :
```bash
uv sync
```

### Running the application
Start the API server with Uvicorn:
```bash
uv run main.py
```
The API should be available at localhost:8000  
Use **localhost:8000/docs** to see all available endpoints

## API Endpoints
All endpoints (disregarding health) accept optional query parameters:  
(start_date, end_date, show_plot)  
With the first two filtering the data and the latter displaying the plot  

## Running tests
Run this command
```bash
uv run pytest

```
