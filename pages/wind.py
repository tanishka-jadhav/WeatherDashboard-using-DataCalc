"""
Wind analysis page
"""
import streamlit as st
import pandas as pd
from config import CLEANED_CSV, WEATHER_CSV
from pathlib import Path


def show():
    st.header("💨 Wind Analysis")
    
    try:
        # Load data
        if Path(CLEANED_CSV).exists():
            df = pd.read_csv(CLEANED_CSV)
        elif Path(WEATHER_CSV).exists():
            df = pd.read_csv(WEATHER_CSV)
        else:
            st.error("No data available")
            return
        
        if 'windspeed' not in df.columns:
            st.error("Wind speed data not available")
            return
        
        # Display chart
        st.subheader("Wind Speed Trend")
        st.bar_chart(df["windspeed"])
        
        # Display statistics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Mean", f"{df['windspeed'].mean():.2f} m/s")
        with col2:
            st.metric("Max", f"{df['windspeed'].max():.2f} m/s")
        with col3:
            st.metric("Min", f"{df['windspeed'].min():.2f} m/s")
        with col4:
            st.metric("Std Dev", f"{df['windspeed'].std():.2f} m/s")
        
    except Exception as e:
        st.error(f"Error in wind analysis: {str(e)}")
