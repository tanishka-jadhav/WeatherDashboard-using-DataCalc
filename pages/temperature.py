"""
Temperature analysis page
"""
import streamlit as st
import pandas as pd
from config import CLEANED_CSV, WEATHER_CSV
from pathlib import Path


def show():
    st.header("🌡️ Temperature Analysis")
    
    try:
        # Load data
        if Path(CLEANED_CSV).exists():
            df = pd.read_csv(CLEANED_CSV)
        elif Path(WEATHER_CSV).exists():
            df = pd.read_csv(WEATHER_CSV)
        else:
            st.error("No data available")
            return
        
        if 'temperature' not in df.columns:
            st.error("Temperature data not available")
            return
        
        # Display chart
        st.subheader("Temperature Trend")
        st.line_chart(df["temperature"])
        
        # Display statistics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Mean", f"{df['temperature'].mean():.2f}°C")
        with col2:
            st.metric("Max", f"{df['temperature'].max():.2f}°C")
        with col3:
            st.metric("Min", f"{df['temperature'].min():.2f}°C")
        with col4:
            st.metric("Std Dev", f"{df['temperature'].std():.2f}°C")
        
    except Exception as e:
        st.error(f"Error in temperature analysis: {str(e)}")
