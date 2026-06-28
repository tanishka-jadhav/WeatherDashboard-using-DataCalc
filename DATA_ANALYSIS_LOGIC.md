# Data Analysis Logic And Project Build Notes

## 1. Project Purpose

This project was built as a weather data analysis dashboard. The main goal is to take raw weather records, clean them, analyze important weather measurements, and show the results in an interactive Streamlit dashboard.

The dataset mainly contains Mumbai weather data with values such as temperature, wind speed, weather code, wind direction, latitude, longitude, and time.

## 2. Dataset Understanding

The CSV file used in this project is:

```text
data/weather_data.csv
```

Important columns in the dataset:

| Column | Meaning |
| --- | --- |
| `record_key` | Unique record identifier |
| `city` | City name |
| `time` | Date and time of weather record |
| `is_day` | Shows whether the record is for day or night |
| `interval` | Data interval |
| `latitude` | City latitude |
| `longitude` | City longitude |
| `windspeed` | Wind speed value |
| `temperature` | Temperature value |
| `weathercode` | Numeric weather condition code |
| `winddirection` | Direction of wind in degrees |

As a data analyst, the first step is to understand what each column represents and decide which columns are useful for analysis. In this project, the most important analytical columns are:

- `temperature`
- `windspeed`
- `time`
- `weathercode`
- `winddirection`
- `city`

## 3. Data Analyst Logic

### Step 1: Load The Dataset

The data is loaded using Pandas:

```python
df = pd.read_csv("data/weather_data.csv")
```

Pandas is used because it makes it easy to inspect rows, columns, missing values, data types, and statistics.

### Step 2: Understand Data Shape

The first analytical question is:

```text
How many records and columns are available?
```

This is useful because it tells us the size of the dataset and whether there is enough data for analysis.

In the dashboard, this is shown as:

```text
Records
```

### Step 3: Check Required Columns

Before analysis, the project checks whether important columns exist.

Required columns:

```text
temperature
windspeed
```

If these columns are missing, temperature and wind analysis cannot be performed correctly.

### Step 4: Clean Duplicate Records

Duplicate rows can give wrong results because repeated records affect averages, maximums, minimums, and charts.

The project removes duplicates using:

```python
df = df.drop_duplicates()
```

### Step 5: Handle Missing Values

Missing values can break charts and calculations. The project fills missing values using forward fill:

```python
df = df.ffill()
```

Forward fill means missing values are filled using the previous available value. This is useful for time-based weather data because nearby records are often related.

### Step 6: Convert Numeric Columns

Some numeric values may be read as text. For correct calculations, they must be converted into numbers.

Numeric columns include:

```text
temperature
windspeed
humidity
pressure
latitude
longitude
winddirection
```

Conversion logic:

```python
df[col] = pd.to_numeric(df[col], errors="coerce")
```

If a value cannot be converted, it becomes `NaN`, and invalid rows are removed.

### Step 7: Convert Time Column

The `time` column is converted into a datetime format:

```python
df["time"] = pd.to_datetime(df["time"], errors="coerce")
```

This allows the dashboard to:

- Sort records by date
- Filter by date range
- Plot time series charts
- Find latest weather record

### Step 8: Decode Weather Codes

The dataset contains numeric weather codes. Numbers are difficult for users to understand, so the project converts them into readable weather descriptions.

Example:

| Weather Code | Meaning |
| --- | --- |
| `0` | Clear sky |
| `1` | Mainly clear |
| `2` | Partly cloudy |
| `3` | Overcast |

This logic is stored in:

```text
utils/weather_codes.py
```

The dashboard adds a readable `condition` column using this mapping.

## 4. Analysis Performed

### Temperature Analysis

Temperature is analyzed to understand weather heat patterns.

Calculated values:

- Average temperature
- Maximum temperature
- Minimum temperature
- Standard deviation
- Temperature trend over time
- Temperature distribution

Why these metrics are useful:

- Average shows normal weather condition.
- Maximum shows hottest record.
- Minimum shows coolest record.
- Standard deviation shows how much temperature changes.
- Trend chart shows whether temperature is increasing or decreasing.
- Distribution shows how often different temperature ranges occur.

### Wind Speed Analysis

Wind speed is analyzed to understand wind behavior.

Calculated values:

- Average wind speed
- Maximum wind speed
- Minimum wind speed
- Standard deviation
- Wind speed trend over time
- Wind direction view

Why these metrics are useful:

- Average wind speed shows general wind condition.
- Maximum wind speed helps identify strong wind events.
- Trend chart shows wind speed changes by date.
- Wind direction chart helps understand the direction from which wind is moving.

### Weather Condition Analysis

Weather code is converted into readable conditions. This helps users understand whether the weather was clear, cloudy, rainy, etc.

The dashboard also shows the most common condition using:

```python
df["condition"].mode()
```

Mode is used because it finds the most frequent category.

### Correlation Analysis

The insights page includes a correlation heatmap.

Correlation helps answer questions like:

```text
Does wind speed increase when temperature increases?
Are numeric weather values related to each other?
```

Correlation values are between `-1` and `1`:

| Value | Meaning |
| --- | --- |
| `1` | Strong positive relationship |
| `0` | No relationship |
| `-1` | Strong negative relationship |

### Trend Analysis

Trend analysis compares the first half of the data with the second half.

Logic:

```python
first_half_mean = df[column].head(len(df)//2).mean()
second_half_mean = df[column].tail(len(df)//2).mean()
```

Decision:

- If second half is greater, trend is `Increasing`.
- If second half is lower, trend is `Decreasing`.
- If both are same, trend is `Stable`.

This gives a simple explanation of whether temperature or wind speed is going up or down.

### Forecasting Logic

The dashboard includes a simple quick forecast.

The quick forecast uses a linear trend:

```python
slope, intercept = np.polyfit(x, y, 1)
```

This estimates the future values based on the existing pattern.

It is useful for demonstration, but it should not be treated as a professional weather prediction model. For more accurate forecasting, a trained machine learning model or weather API forecast should be used.

## 5. Dashboard Features Built

The project dashboard includes:

- Overview page
- Temperature analysis page
- Wind analysis page
- Insights page
- Forecasting page
- Data explorer page
- Sidebar filters
- CSV download
- Excel download
- DataCalc refresh button
- Styled UI with custom CSS

## 6. Project Build From Scratch

### Step 1: Create Project Folder

```powershell
mkdir WeatherDashboard
cd WeatherDashboard
```

### Step 2: Create Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Required Libraries

The required packages were added to:

```text
requirements.txt
```

Then installed using:

```powershell
pip install -r requirements.txt
```

### Step 4: Create Configuration File

The `config.py` file stores paths and API settings.

It defines:

- Data folder
- CSV file paths
- Database path
- DataCalc API endpoint
- Dataset name
- Log folder
- Model folder

### Step 5: Create Data Fetching Module

The `data_fetcher.py` file was created to get weather data from DataCalc.

It sends a POST request to:

```text
https://datacalc.vercel.app/api/v1/query
```

Request body:

```json
{
  "dataset": "open-meteo-mumbai",
  "max_rows": 50
}
```

The response is converted into a DataFrame and saved as CSV.

### Step 6: Create Data Cleaning Module

The `data_cleaning.py` file was created to:

- Remove duplicates
- Fill missing values
- Convert numeric columns
- Remove invalid rows
- Validate important columns

### Step 7: Create Analytics Module

The `analytics.py` file was created to calculate:

- Mean
- Maximum
- Minimum
- Median
- Standard deviation

### Step 8: Create Insights Module

The `insights.py` file was created to generate:

- Temperature summary
- Wind summary
- Range
- Basic trend

### Step 9: Create Database Module

The `database.py` file was created to define a SQLite database model.

Database location:

```text
database/weather.db
```

Table name:

```text
weather_records
```

### Step 10: Create Streamlit App

The `app.py` file was created as the main dashboard.

It loads data from:

```text
data/cleaned_weather_data.csv
```

If cleaned data is not available, it loads:

```text
data/weather_data.csv
```

The dashboard was then divided into pages:

- Overview
- Temperature
- Wind
- Insights
- Forecasting
- Data Explorer

### Step 11: Add UI Styling

The `assets/styles.css` file was created to improve dashboard appearance.

It adds:

- Hero section
- Metric cards
- Better spacing
- Sidebar styling
- Responsive layout

### Step 12: Add Download Functionality

The Data Explorer page allows users to download filtered data as:

- CSV
- Excel

This helps users export the analyzed dataset.

## 7. Complete Data Flow

```text
DataCalc API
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
analytics.py and insights.py
     |
     v
app.py Streamlit Dashboard
```

## 8. How To Run The Project

Run these commands:

```powershell
cd C:\Users\Tanishka\OneDrive\Desktop\WeatherDashboard
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Open in browser:

```text
http://localhost:8501
```

## 9. Final Data Analyst Summary

As a data analyst, the work followed this process:

1. Understand the dataset columns.
2. Select useful weather variables.
3. Clean missing and duplicate values.
4. Convert columns into correct data types.
5. Create useful weather metrics.
6. Visualize trends using charts.
7. Add filters for interactive exploration.
8. Generate insights from statistical summaries.
9. Export processed data for reporting.
10. Build a dashboard so non-technical users can understand the data easily.

This project is a complete example of a data analytics workflow: data collection, cleaning, analysis, visualization, and reporting.

