"""
Analytics module
Performs statistical analysis on weather data
"""
import pandas as pd
import numpy as np
from utils.logger import get_logger

logger = get_logger(__name__)


def calculate_statistics(df):
    """
    Calculate statistical metrics for weather data
    Args:
        df: Weather dataframe
    Returns:
        dict: Statistical summary
    """
    try:
        stats = {}
        
        if 'temperature' in df.columns:
            stats['temperature'] = {
                'mean': df['temperature'].mean(),
                'max': df['temperature'].max(),
                'min': df['temperature'].min(),
                'std': df['temperature'].std(),
                'median': df['temperature'].median()
            }
        
        if 'windspeed' in df.columns:
            stats['windspeed'] = {
                'mean': df['windspeed'].mean(),
                'max': df['windspeed'].max(),
                'min': df['windspeed'].min(),
                'std': df['windspeed'].std(),
                'median': df['windspeed'].median()
            }
        
        logger.info("Statistics calculated successfully")
        return stats
        
    except Exception as e:
        logger.error(f"Error calculating statistics: {str(e)}")
        raise


def generate_insights(df, stats):
    """
    Generate actionable insights from analytics
    Args:
        df: Weather dataframe
        stats: Statistics dictionary
    Returns:
        dict: Insights
    """
    try:
        insights = {}
        
        if 'temperature' in stats:
            temp_stats = stats['temperature']
            insights['temperature_insights'] = f"Average temperature is {temp_stats['mean']:.1f}°C"
        
        if 'windspeed' in stats:
            wind_stats = stats['windspeed']
            insights['wind_insights'] = f"Average wind speed is {wind_stats['mean']:.1f} m/s"
        
        logger.info("Insights generated")
        return insights
        
    except Exception as e:
        logger.error(f"Error generating insights: {str(e)}")
        raise
