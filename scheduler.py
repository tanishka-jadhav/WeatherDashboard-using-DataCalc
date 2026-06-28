"""
Scheduler module
Manages scheduled tasks and data refresh
"""
import schedule
import time
import pandas as pd
from utils.logger import get_logger
from data_fetcher import fetch_weather_data, save_raw_data
from data_cleaning import clean_weather_data
from config import WEATHER_CSV, CLEANED_CSV

logger = get_logger(__name__)


def scheduled_data_fetch():
    """Scheduled task to fetch weather data"""
    try:
        logger.info("Running scheduled data fetch...")
        df = fetch_weather_data()
        save_raw_data(df, WEATHER_CSV)
        logger.info("Scheduled data fetch completed")
    except Exception as e:
        logger.error(f"Scheduled task failed: {str(e)}")


def scheduled_data_cleaning():
    """Scheduled task to clean weather data"""
    try:
        logger.info("Running scheduled data cleaning...")
        df = pd.read_csv(WEATHER_CSV)
        cleaned_df = clean_weather_data(df)
        cleaned_df.to_csv(CLEANED_CSV, index=False)
        logger.info("Scheduled data cleaning completed")
    except Exception as e:
        logger.error(f"Scheduled cleaning failed: {str(e)}")


def start_scheduler():
    """Start the task scheduler"""
    schedule.every(6).hours.do(scheduled_data_fetch)
    schedule.every(1).days.do(scheduled_data_cleaning)
    
    logger.info("Scheduler started")
    
    while True:
        schedule.run_pending()
        time.sleep(60)


if __name__ == "__main__":
    start_scheduler()
