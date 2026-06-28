"""
Helper utilities module
Common utility functions
"""
import pandas as pd
from utils.logger import get_logger

logger = get_logger(__name__)


def load_csv_file(filepath):
    """
    Load CSV file safely
    Args:
        filepath: Path to CSV file
    Returns:
        pd.DataFrame: Loaded dataframe or None
    """
    try:
        df = pd.read_csv(filepath)
        logger.info(f"Loaded {len(df)} records from {filepath}")
        return df
    except Exception as e:
        logger.error(f"Error loading CSV: {str(e)}")
        return None


def save_csv_file(df, filepath):
    """
    Save dataframe to CSV safely
    Args:
        df: Dataframe to save
        filepath: Destination path
    Returns:
        bool: Success status
    """
    try:
        df.to_csv(filepath, index=False)
        logger.info(f"Saved {len(df)} records to {filepath}")
        return True
    except Exception as e:
        logger.error(f"Error saving CSV: {str(e)}")
        return False
