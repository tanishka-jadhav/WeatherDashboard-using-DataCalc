"""
Configuration module for Weather Intelligence Dashboard
"""
import os
from pathlib import Path

# Project root
PROJECT_ROOT = Path(__file__).parent

# API Configuration
try:
    import streamlit as st
    API_KEY = st.secrets.get("weather_api", {}).get("key", os.getenv("WEATHER_API_KEY", "dc_live_sk_wEJ76RSz2d-q3QzOmvqyBLSFqtltEF4u"))
except:
    API_KEY = os.getenv("WEATHER_API_KEY", "dc_live_sk_wEJ76RSz2d-q3QzOmvqyBLSFqtltEF4u")
API_ENDPOINT = "https://datacalc.vercel.app/api/v1/query"

# Database Configuration
DATABASE_PATH = PROJECT_ROOT / "database" / "weather.db"
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

# Data Configuration
DATA_DIR = PROJECT_ROOT / "data"
WEATHER_CSV = DATA_DIR / "weather_data.csv"
CLEANED_CSV = DATA_DIR / "cleaned_weather_data.csv"
FORECAST_CSV = DATA_DIR / "forecast_output.csv"

# Logs Configuration
LOG_DIR = PROJECT_ROOT / "logs"
WEATHER_LOG = LOG_DIR / "weather.log"
INGESTION_LOG = LOG_DIR / "ingestion.log"
FORECASTING_LOG = LOG_DIR / "forecasting.log"

# Models Configuration
MODELS_DIR = PROJECT_ROOT / "models"

# Reports Configuration
REPORTS_DIR = PROJECT_ROOT / "reports"

# Streamlit Configuration
STREAMLIT_CONFIG = PROJECT_ROOT / ".streamlit" / "config.toml"

# Dataset Configuration
DATASET_NAME = "open-meteo-mumbai"
MAX_ROWS = 50
