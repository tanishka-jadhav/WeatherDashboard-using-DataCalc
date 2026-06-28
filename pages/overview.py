"""
Overview page
Displays dashboard overview and key metrics
"""
import streamlit as st
import pandas as pd
from config import CLEANED_CSV, WEATHER_CSV
from pathlib import Path


def show():
    st.header("📊 Dashboard Overview")
    
    try:
        # Load data
        if Path(CLEANED_CSV).exists():
            df = pd.read_csv(CLEANED_CSV)
        elif Path(WEATHER_CSV).exists():
            df = pd.read_csv(WEATHER_CSV)
        else:
            st.error("No data available")
            return
        
        # Display metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Records", len(df))
        with col2:
            st.metric("Avg Temperature", f"{df['temperature'].mean():.1f}°C")
        with col3:
            st.metric("Avg Wind Speed", f"{df['windspeed'].mean():.1f} m/s")
        with col4:
            st.metric("Data Points", len(df))
        
        # Display sample data
        st.subheader("Recent Data")
        st.dataframe(df.head(10), use_container_width=True)
        
    except Exception as e:
        st.error(f"Error loading overview: {str(e)}")
