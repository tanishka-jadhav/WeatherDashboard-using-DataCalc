"""
Data Cleaning module
Handles data preprocessing and cleaning
"""
import pandas as pd
import numpy as np
from utils.logger import get_logger

logger = get_logger(__name__)


def clean_weather_data(df):
    """
    Clean weather data
    Args:
        df: Raw weather dataframe
    Returns:
        pd.DataFrame: Cleaned dataframe
    """
    try:
        logger.info("Starting data cleaning process...")
        
        # Remove duplicates
        df = df.drop_duplicates()
        
        # Handle missing values
        df = df.fillna(method='ffill')
        
        # Convert temperature columns to numeric
        numeric_cols = ['temperature', 'windspeed', 'humidity', 'pressure']
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        
        # Remove rows with NaN values after conversion
        df = df.dropna()
        
        logger.info(f"Data cleaning completed. Shape: {df.shape}")
        return df
        
    except Exception as e:
        logger.error(f"Error during data cleaning: {str(e)}")
        raise


def validate_data(df):
    """
    Validate data quality
    Args:
        df: Dataframe to validate
    Returns:
        bool: True if valid, False otherwise
    """
    try:
        # Check for required columns
        required_cols = ['temperature', 'windspeed']
        missing_cols = [col for col in required_cols if col not in df.columns]
        
        if missing_cols:
            logger.warning(f"Missing required columns: {missing_cols}")
            return False
        
        # Check for empty dataframe
        if df.empty:
            logger.warning("Dataframe is empty")
            return False
        
        logger.info("Data validation passed")
        return True
        
    except Exception as e:
        logger.error(f"Error during validation: {str(e)}")
        return False
