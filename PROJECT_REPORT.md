# Project Report: Weather Intelligence Dashboard

## 1. Title

Weather Intelligence Dashboard Using Streamlit And DataCalc API

## 2. Introduction

The Weather Intelligence Dashboard is a Python-based web application developed using Streamlit. The project collects weather data from the DataCalc website/API, processes the data, and presents it in an interactive dashboard. The dashboard helps users understand temperature and wind speed patterns through charts, metrics, data tables, and basic insights.

This project was created to demonstrate how external weather data can be fetched, cleaned, analyzed, stored, and visualized using a simple data science workflow.

## 3. Objectives

The main objectives of the project are:

- To fetch weather data from the DataCalc API.
- To store weather data in CSV format.
- To clean and validate raw weather data.
- To calculate statistical summaries for temperature and wind speed.
- To build an interactive Streamlit dashboard.
- To prepare the project for future machine learning forecasting.
- To organize the code into separate modules for maintainability.

## 4. Technology Stack

| Area | Technology |
| --- | --- |
| Programming Language | Python |
| Dashboard Framework | Streamlit |
| Data Handling | Pandas, NumPy |
| API Communication | Requests |
| Visualization | Streamlit charts, Plotly support |
| Machine Learning | Scikit-learn |
| Model Storage | Joblib |
| Database | SQLite with SQLAlchemy |
| Scheduling | Schedule |
| Configuration | Python config file and Streamlit secrets |

## 5. Dataset And Data Source

The project uses weather data from the DataCalc API.

API endpoint:

```text
https://datacalc.vercel.app/api/v1/query
```

Dataset name:

```text
open-meteo-mumbai
```

The dataset contains Mumbai weather records. Important columns include:

- City
- Time
- Latitude
- Longitude
- Temperature
- Wind speed
- Weather code
- Wind direction
- Day/night value

The raw data is stored in:

```text
data/weather_data.csv
```

## 6. System Architecture

The project follows a modular architecture.

```text
DataCalc API
    |
    v
Data Fetching Module
    |
    v
CSV Storage
    |
    v
Data Cleaning Module
    |
    v
Analytics And Insights Modules
    |
    v
Streamlit Dashboard
```

Each module has a specific role:

| Module | Purpose |
| --- | --- |
| `config.py` | Stores API, file path, database, and project settings |
| `data_fetcher.py` | Fetches weather data from DataCalc |
| `data_cleaning.py` | Cleans and validates weather data |
| `analytics.py` | Calculates statistical summaries |
| `insights.py` | Generates weather insights and trend information |
| `forecasting.py` | Provides model-building functions for future prediction |
| `database.py` | Defines SQLite database model and connection |
| `scheduler.py` | Supports scheduled fetching and cleaning |
| `app.py` | Runs the main Streamlit dashboard |

## 7. Methodology

### 7.1 Project Setup

First, a project folder was created. A Python virtual environment was added to manage dependencies. Required libraries were listed in `requirements.txt` and installed using pip.

Main setup commands:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 7.2 Data Collection

Weather data is collected from DataCalc using a POST request. The request sends the dataset name and maximum number of rows. Authentication is handled using a bearer token.

The fetched rows are converted into a Pandas DataFrame and saved as a CSV file.

### 7.3 Data Cleaning

The raw data is cleaned using Pandas.

Cleaning operations include:

- Removing duplicate records
- Filling missing values
- Converting numeric columns to numeric data types
- Removing invalid rows
- Checking required columns

This improves data quality before analysis and visualization.

### 7.4 Data Analysis

The project calculates descriptive statistics for temperature and wind speed.

Calculated values include:

- Mean
- Minimum
- Maximum
- Median
- Standard deviation

These values are shown in the dashboard as metrics.

### 7.5 Insight Generation

The insights module generates summary information such as average, range, and trend. Trend is calculated by comparing values in the first half and second half of the dataset.

### 7.6 Dashboard Development

The dashboard was built with Streamlit. It provides a sidebar menu for navigation and displays weather data using metrics, charts, and data tables.

Main dashboard pages:

- Overview
- Temperature Analysis
- Wind Analysis
- Forecasting
- Data Explorer
- Insights

### 7.7 Forecasting Preparation

The forecasting module includes functions to train Linear Regression and Random Forest models. These functions prepare the project for future weather prediction features.

## 8. Features

The current project includes:

- Data fetching from DataCalc API
- CSV-based weather data storage
- Data cleaning and validation
- Streamlit dashboard
- Temperature metrics and chart
- Wind speed metrics and chart
- Data explorer
- Logging support
- SQLite database model
- Forecasting module structure
- Scheduled task structure
- Unit test folder

## 9. How To Run The Project

Use these commands in PowerShell:

```powershell
cd C:\Users\Tanishka\OneDrive\Desktop\WeatherDashboard
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

After running the app, open:

```text
http://localhost:8501
```

If PowerShell blocks virtual environment activation, run:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## 10. Testing

Unit tests are stored in the `tests/` folder.

Run tests using:

```powershell
python -m pytest tests/
```

## 11. Results

The final dashboard successfully loads weather data from CSV and displays it in a browser. Users can view:

- Total number of records
- Average temperature
- Average wind speed
- Temperature trend
- Wind speed trend
- Sample weather data
- Full data table

The project also includes a foundation for advanced insights, forecasting, database storage, and scheduled data refresh.

## 12. Limitations

Current limitations include:

- Forecasting page is not fully implemented in the dashboard UI.
- Scheduler cleaning function needs a pandas import before it can run correctly.
- Database insert and read operations are not fully connected to the dashboard.
- API availability depends on DataCalc service and API key validity.
- Dashboard currently uses basic Streamlit charts.

## 13. Future Scope

Future improvements can include:

- Complete forecasting dashboard with model predictions.
- Add live refresh button for fetching latest DataCalc data.
- Store fetched data automatically in SQLite.
- Add Plotly charts for better interactivity.
- Add Excel and PDF report export.
- Add more weather parameters such as humidity and pressure if available.
- Add user-selected city or dataset options.
- Add deployment on Streamlit Cloud.

## 14. Conclusion

The Weather Intelligence Dashboard demonstrates a complete beginner-friendly data science project workflow. It starts from fetching data through the DataCalc API, continues with cleaning and analysis, and ends with an interactive dashboard made in Streamlit. The modular code structure makes the project easy to understand, maintain, and extend with more advanced features such as forecasting and automated data refresh.

