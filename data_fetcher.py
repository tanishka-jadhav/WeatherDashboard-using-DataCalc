"""
Data Fetcher module
Handles fetching weather data from external APIs
"""
import requests
import pandas as pd
from config import API_ENDPOINT, API_KEY, DATASET_NAME, MAX_ROWS
from utils.logger import get_logger

logger = get_logger(__name__)


def fetch_weather_data():
    """
    Fetch weather data from the API
    Returns:
        pd.DataFrame: Weather data
    """
    try:
        logger.info("Fetching weather data from API...")
        
        res = requests.post(
            API_ENDPOINT,
            headers={
                "Authorization": f"Bearer {API_KEY}"
            },
            json={
                "dataset": DATASET_NAME,
                "max_rows": MAX_ROWS
            }
        )
        
        res.raise_for_status()
        data = res.json()
        rows = data.get("rows", [])
        df = pd.DataFrame(rows)
        
        logger.info(f"Successfully fetched {len(df)} records")
        return df
        
    except requests.exceptions.RequestException as e:
        logger.error(f"API request failed: {str(e)}")
        raise
    except Exception as e:
        logger.error(f"Error fetching data: {str(e)}")
        raise


def save_raw_data(df, filepath):
    """Save raw weather data to CSV"""
    try:
        df.to_csv(filepath, index=False)
        logger.info(f"Raw data saved to {filepath}")
    except Exception as e:
        logger.error(f"Error saving data: {str(e)}")
        raise
