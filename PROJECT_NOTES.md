# Weather Intelligence Dashboard - Project Notes

## 1. Project Idea

This project is a weather intelligence dashboard made with Python and Streamlit. The goal is to fetch weather data from the DataCalc website/API, clean and store the data, analyze important weather values, and display the results in an interactive dashboard.

The dashboard focuses mainly on:

- Temperature analysis
- Wind speed analysis
- Weather data exploration
- Basic statistical insights
- Future forecasting support

## 2. Tools And Technologies Used

- Python: Main programming language
- Streamlit: Web dashboard framework
- Pandas: Data loading, cleaning, and analysis
- NumPy: Numerical operations
- Plotly/Streamlit charts: Data visualization
- Requests: API connection with DataCalc
- SQLAlchemy: SQLite database support
- Scikit-learn: Machine learning model support
- Joblib: Saving and loading trained models
- Schedule: Scheduled data refresh support
- Open-Meteo/DataCalc dataset: Weather data source

## 3. Folder Structure Created

The project was organized into separate files and folders so each part has a clear responsibility.

```text
WeatherDashboard/
|-- app.py
|-- config.py
|-- data_fetcher.py
|-- data_cleaning.py
|-- analytics.py
|-- forecasting.py
|-- insights.py
|-- database.py
|-- scheduler.py
|-- requirements.txt
|-- README.md
|-- PROJECT_NOTES.md
|-- PROJECT_REPORT.md
|
|-- assets/
|   |-- styles.css
|
|-- data/
|   |-- weather_data.csv
|
|-- database/
|   |-- weather.db
|
|-- logs/
|
|-- models/
|
|-- pages/
|   |-- overview.py
|   |-- temperature.py
|   |-- wind.py
|   |-- forecasting_page.py
|   |-- explorer.py
|   |-- insights_page.py
|
|-- tests/
|
|-- utils/
```

## 4. Step-By-Step Project Creation

### Step 1: Create The Project Folder

A new folder named `WeatherDashboard` was created to store the complete project.

```powershell
mkdir WeatherDashboard
cd WeatherDashboard
```

### Step 2: Create A Python Virtual Environment

A virtual environment was created to keep project dependencies separate from the system Python installation.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, this command can be used once:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### Step 3: Create `requirements.txt`

All required Python packages were listed in `requirements.txt`.

```text
streamlit
pandas
numpy
plotly
scikit-learn
requests
sqlalchemy
streamlit-autorefresh
joblib
python-dateutil
pytz
openpyxl
schedule
```

Then the dependencies were installed:

```powershell
pip install -r requirements.txt
```

### Step 4: Configure The Project

The `config.py` file was created to keep all important settings in one place.

It contains:

- Project root path
- DataCalc API endpoint
- API key loading logic
- Dataset name
- CSV file paths
- Database path
- Logs folder path
- Models folder path

Important settings:

```python
API_ENDPOINT = "https://datacalc.vercel.app/api/v1/query"
DATASET_NAME = "open-meteo-mumbai"
MAX_ROWS = 50
```

The project reads an API key from Streamlit secrets or from an environment variable.

### Step 5: Connect With DataCalc Website/API

The `data_fetcher.py` file was created to fetch weather data from DataCalc.

The API request uses:

- POST method
- Bearer token authorization
- Dataset name: `open-meteo-mumbai`
- Maximum row limit: `50`

Basic API flow:

```python
res = requests.post(
    API_ENDPOINT,
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={
        "dataset": DATASET_NAME,
        "max_rows": MAX_ROWS
    }
)
```

After the API response is received:

1. The JSON response is read.
2. The `rows` data is extracted.
3. The rows are converted into a Pandas DataFrame.
4. The data can be saved as a CSV file.

### Step 6: Store Raw Weather Data

The fetched data is saved in:

```text
data/weather_data.csv
```

The sample dataset contains columns such as:

- `record_key`
- `city`
- `time`
- `is_day`
- `interval`
- `latitude`
- `longitude`
- `windspeed`
- `temperature`
- `weathercode`
- `winddirection`

Example row:

```text
mumbai-2026-06-16,Mumbai,2026-06-16T03:00,1,900,19.07,72.87,9.2,30.5,1,270
```

### Step 7: Clean The Data

The `data_cleaning.py` file was created for preprocessing.

Cleaning steps:

1. Remove duplicate rows.
2. Fill missing values using forward fill.
3. Convert numeric columns into valid numbers.
4. Remove rows that still contain invalid values.
5. Validate that required columns exist.

Required columns:

- `temperature`
- `windspeed`

The cleaned file path is configured as:

```text
data/cleaned_weather_data.csv
```

### Step 8: Add Analytics

The `analytics.py` file was created to calculate useful statistics.

For temperature and wind speed, the project calculates:

- Mean
- Maximum
- Minimum
- Standard deviation
- Median

It also generates simple text insights, for example:

```text
Average temperature is 30.1 C
Average wind speed is 11.2 m/s
```

### Step 9: Add Advanced Insights

The `insights.py` file was created for more detailed summaries.

It calculates:

- Average value
- Maximum value
- Minimum value
- Range
- Basic trend

The trend is calculated by comparing the first half of the dataset with the second half.

Possible trend values:

- Increasing
- Decreasing
- Stable
- Insufficient data

### Step 10: Add Forecasting Support

The `forecasting.py` file was created for future machine learning forecasting.

It supports two model types:

- Linear Regression
- Random Forest Regressor

Forecasting functions were added for:

- Temperature prediction
- Wind speed prediction

The project can also save and load trained models using Joblib.

Model files are stored in:

```text
models/
```

### Step 11: Add SQLite Database Support

The `database.py` file was created to support persistent storage with SQLite.

The database model is named:

```text
WeatherRecord
```

It includes fields for:

- Timestamp
- Temperature
- Wind speed
- Humidity
- Pressure
- Weather condition

Database path:

```text
database/weather.db
```

### Step 12: Build The Streamlit Dashboard

The main dashboard file is:

```text
app.py
```

It sets up:

- Page title
- Page icon
- Wide layout
- Sidebar navigation
- Main dashboard content

The sidebar contains these pages:

- Overview
- Temperature Analysis
- Wind Analysis
- Forecasting
- Data Explorer
- Insights

The app loads data in this order:

1. First it checks for `data/cleaned_weather_data.csv`.
2. If cleaned data is not found, it uses `data/weather_data.csv`.
3. If no data is available, it shows a warning.

### Step 13: Create Dashboard Pages

The `pages/` folder was created for separate Streamlit page components.

Page files:

- `overview.py`: Shows total records, average temperature, average wind speed, and sample data.
- `temperature.py`: Shows temperature trend and temperature statistics.
- `wind.py`: Shows wind speed trend and wind statistics.
- `forecasting_page.py`: Placeholder for forecasting features.
- `explorer.py`: Data exploration page.
- `insights_page.py`: Insights page.

### Step 14: Add Logging

The `utils/logger.py` helper was added so modules can write logs.

Logs are saved in:

```text
logs/
```

This helps with:

- Debugging API errors
- Tracking data fetch status
- Tracking analytics and cleaning status
- Understanding application failures

### Step 15: Add Scheduler Support

The `scheduler.py` file was created to automate data refresh tasks.

Planned schedule:

- Fetch weather data every 6 hours.
- Clean weather data once per day.

Note: The current scheduler file needs `import pandas as pd` before scheduled cleaning can run successfully.

### Step 16: Add Tests

The `tests/` folder was created for unit tests.

Test files include:

- `test_fetcher.py`
- `test_database.py`
- `test_analytics.py`
- `test_forecasting.py`

Tests can be run with:

```powershell
python -m pytest tests/
```

## 5. How To Run The Project

Open PowerShell in the project folder and run:

```powershell
cd C:\Users\Tanishka\OneDrive\Desktop\WeatherDashboard
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Then open:

```text
http://localhost:8501
```

## 6. Data Flow

```text
DataCalc Website/API
        |
        v
data_fetcher.py
        |
        v
data/weather_data.csv
        |
        v
data_cleaning.py
        |
        v
data/cleaned_weather_data.csv
        |
        v
analytics.py / insights.py / forecasting.py
        |
        v
app.py Streamlit Dashboard
```

## 7. Important Commands

Create virtual environment:

```powershell
python -m venv .venv
```

Activate virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run dashboard:

```powershell
streamlit run app.py
```

Run tests:

```powershell
python -m pytest tests/
```

Deactivate environment:

```powershell
deactivate
```

## 8. Future Improvements

- Add complete forecasting page UI.
- Train and display real prediction results.
- Add charts using Plotly for better visuals.
- Add database insert and fetch functions.
- Add a manual "Fetch Latest Data" button in Streamlit.
- Fix scheduler by importing pandas.
- Add authentication for admin-only data refresh.
- Add export options for CSV and Excel reports.
- Add better error handling if the DataCalc API is unavailable.

