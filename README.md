# Weather Intelligence Dashboard

A comprehensive weather data analysis and forecasting dashboard built with Streamlit.

## Features

- **Real-time Data Fetching**: Fetch weather data from the DataCalc API
- **Modern Dashboard UI**: Styled hero section, sidebar controls, metric cards, and responsive layout
- **Interactive Filters**: Filter records by city, date range, and weather condition
- **Data Analysis**: Statistical analysis and interactive Plotly visualization
- **Temperature & Wind Analysis**: Trend charts, distribution charts, wind direction view, and detailed metrics
- **Quick Forecasting**: Simple trend-based future forecast for temperature or wind speed
- **Data Explorer**: Search, select columns, browse data, and download CSV or Excel files
- **Insights Dashboard**: Advanced summaries, trend detection, and correlation heatmap
- **Database Storage**: SQLite database for persistent storage
- **Logging**: Comprehensive logging for debugging

## Project Structure

```
weather_intelligence_dashboard/
├── app.py                 # Main Streamlit application
├── config.py             # Configuration settings
├── database.py           # Database operations
├── data_fetcher.py       # API data fetching
├── data_cleaning.py      # Data preprocessing
├── analytics.py          # Statistical analysis
├── forecasting.py        # ML models for forecasting
├── insights.py           # Advanced insights
├── scheduler.py          # Scheduled tasks
├── requirements.txt      # Project dependencies
├── README.md            # This file
│
├── assets/              # Static assets
├── data/                # Data files
├── database/            # Database files
├── logs/                # Application logs
├── models/              # Trained ML models
├── reports/             # Generated reports
├── pages/               # Streamlit multi-page components
├── utils/               # Utility modules
├── tests/               # Unit tests
└── .streamlit/          # Streamlit configuration
```

## Installation

1. Create a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
# Create a .streamlit/secrets.toml file
[weather_api]
key = "YOUR_API_KEY"
```

## Usage

Run the dashboard:
```bash
streamlit run app.py
```

The dashboard will be available at `http://localhost:8501`

If the existing virtual environment points to a missing Python installation, recreate it:

```powershell
Remove-Item -Recurse -Force .venv
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Configuration

Edit `config.py` to customize:
- API endpoints
- Database paths
- Data locations
- Logging settings

## Testing

Run unit tests:
```bash
python -m pytest tests/
```

## API Keys

Register for a free API key at:
- [Open-Meteo](https://open-meteo.com/)
- [DataCalc](https://datacalc.vercel.app/)

## License

MIT License

## Contact

For questions or issues, please open an issue on the repository.
# Weather-Application-using-DataCalc
# WeatherDashboard-using-DataCalc
# WeatherDashboard-using-DataCalc
# WeatherDashboard-using-DataCalc
# Weather
# Weather
# Weather git init git add README.md git commit -m first commit git branch -M main git remote add origin https://github.com/tanishka-jadhav/Weather.git git push -u origin main
# Weather

https://docs.google.com/document/d/1CLU5AC0ggTECQ5OKNE2CsnhBolpfz9oDKaOQLGds-04/edit?tab=t.0
