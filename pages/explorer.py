"""
Data explorer page
"""
import streamlit as st
import pandas as pd
from config import CLEANED_CSV, WEATHER_CSV
from pathlib import Path


def show():
    st.header("🔍 Data Explorer")
    
    try:
        # Load data
        if Path(CLEANED_CSV).exists():
            df = pd.read_csv(CLEANED_CSV)
        elif Path(WEATHER_CSV).exists():
            df = pd.read_csv(WEATHER_CSV)
        else:
            st.error("No data available")
            return
        
        # Display controls
        col1, col2 = st.columns(2)
        with col1:
            rows = st.slider("Rows to display", 1, len(df), 10)
        with col2:
            st.write(f"Total rows: {len(df)}")
        
        # Display data
        st.dataframe(df.head(rows), use_container_width=True)
        
        # Download option
        csv = df.to_csv(index=False)
        st.download_button(
            label="Download data as CSV",
            data=csv,
            file_name="weather_data.csv",
            mime="text/csv"
        )
        
    except Exception as e:
        st.error(f"Error in data explorer: {str(e)}")
