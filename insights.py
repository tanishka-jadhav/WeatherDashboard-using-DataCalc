"""
Insights module
Generates advanced insights and recommendations
"""
import pandas as pd
from utils.logger import get_logger

logger = get_logger(__name__)


def generate_weather_insights(df, stats):
    """
    Generate comprehensive weather insights
    Args:
        df: Weather dataframe
        stats: Statistics dictionary
    Returns:
        dict: Comprehensive insights
    """
    try:
        insights = {}
        
        if 'temperature' in stats:
            temp_data = stats['temperature']
            insights['temperature_summary'] = {
                'average': round(temp_data['mean'], 2),
                'maximum': round(temp_data['max'], 2),
                'minimum': round(temp_data['min'], 2),
                'range': round(temp_data['max'] - temp_data['min'], 2),
                'trend': analyze_trend(df, 'temperature')
            }
        
        if 'windspeed' in stats:
            wind_data = stats['windspeed']
            insights['wind_summary'] = {
                'average': round(wind_data['mean'], 2),
                'maximum': round(wind_data['max'], 2),
                'minimum': round(wind_data['min'], 2),
                'trend': analyze_trend(df, 'windspeed')
            }
        
        logger.info("Comprehensive insights generated")
        return insights
        
    except Exception as e:
        logger.error(f"Error generating insights: {str(e)}")
        raise


def analyze_trend(df, column):
    """
    Analyze trend in a column
    Args:
        df: Dataframe
        column: Column name
    Returns:
        str: Trend description
    """
    try:
        if len(df) < 2:
            return "Insufficient data"
        
        first_half_mean = df[column].head(len(df)//2).mean()
        second_half_mean = df[column].tail(len(df)//2).mean()
        
        if second_half_mean > first_half_mean:
            return "Increasing"
        elif second_half_mean < first_half_mean:
            return "Decreasing"
        else:
            return "Stable"
    except Exception as e:
        logger.error(f"Error analyzing trend: {str(e)}")
        return "Unable to determine"
