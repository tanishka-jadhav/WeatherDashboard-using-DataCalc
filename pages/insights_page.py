"""
Insights page
Advanced weather insights and analytics
"""
import streamlit as st
import pandas as pd
from config import CLEANED_CSV, WEATHER_CSV
from insights import generate_weather_insights
from analytics import calculate_statistics
from pathlib import Path


def show():
    st.header("💡 Weather Insights")
    
    try:
        # Load data
        if Path(CLEANED_CSV).exists():
            df = pd.read_csv(CLEANED_CSV)
        elif Path(WEATHER_CSV).exists():
            df = pd.read_csv(WEATHER_CSV)
        else:
            st.error("No data available")
            return
        
        # Calculate statistics
        stats = calculate_statistics(df)
        
        # Generate insights
        weather_insights = generate_weather_insights(df, stats)
        
        # Display insights
        if 'temperature_summary' in weather_insights:
            st.subheader("🌡️ Temperature Insights")
            temp_info = weather_insights['temperature_summary']
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Average", f"{temp_info['average']:.1f}°C")
            with col2:
                st.metric("Range", f"{temp_info['range']:.1f}°C")
            with col3:
                st.metric("Trend", temp_info['trend'])
        
        if 'wind_summary' in weather_insights:
            st.subheader("💨 Wind Insights")
            wind_info = weather_insights['wind_summary']
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Average", f"{wind_info['average']:.1f} m/s")
            with col2:
                st.metric("Max", f"{wind_info['maximum']:.1f} m/s")
            with col3:
                st.metric("Trend", wind_info['trend'])
        
    except Exception as e:
        st.error(f"Error generating insights: {str(e)}")
