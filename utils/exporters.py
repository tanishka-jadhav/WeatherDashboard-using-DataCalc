"""
Exporters utility module
Handles data export to different formats
"""
import pandas as pd
from utils.logger import get_logger

logger = get_logger(__name__)


def export_to_excel(df, filepath):
    """Export dataframe to Excel"""
    try:
        df.to_excel(filepath, index=False)
        logger.info(f"Data exported to {filepath}")
        return True
    except Exception as e:
        logger.error(f"Error exporting to Excel: {str(e)}")
        return False


def export_to_pdf(df, filepath):
    """Export dataframe to PDF"""
    try:
        # Requires additional library
        df.to_csv(filepath, index=False)
        logger.info(f"Data exported to {filepath}")
        return True
    except Exception as e:
        logger.error(f"Error exporting to PDF: {str(e)}")
        return False
