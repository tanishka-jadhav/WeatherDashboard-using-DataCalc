"""
Main Streamlit application for Weather Intelligence Dashboard.
"""
from io import BytesIO
from pathlib import Path
import sys

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from analytics import calculate_statistics
from config import CLEANED_CSV, WEATHER_CSV
from data_cleaning import clean_weather_data, validate_data
from data_fetcher import fetch_weather_data, save_raw_data
from insights import generate_weather_insights
from utils.logger import get_logger
from utils.weather_codes import get_weather_description


sys.path.insert(0, str(Path(__file__).parent))
logger = get_logger(__name__)

st.set_page_config(
    page_title="Weather Intelligence Dashboard",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded",
)


def load_styles():
    css_path = Path("assets/styles.css")
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text()}</style>", unsafe_allow_html=True)


@st.cache_data(show_spinner=False)
def load_weather_data():
    source = None
    if Path(CLEANED_CSV).exists():
        source = CLEANED_CSV
    elif Path(WEATHER_CSV).exists():
        source = WEATHER_CSV

    if source is None:
        return pd.DataFrame(), "No file found"

    df = pd.read_csv(source)
    return prepare_dataframe(df), Path(source).name


def prepare_dataframe(df):
    df = df.copy()

    for column in ["temperature", "windspeed", "humidity", "pressure", "latitude", "longitude", "winddirection"]:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    if "time" in df.columns:
        df["time"] = pd.to_datetime(df["time"], errors="coerce")
        df = df.sort_values("time")

    if "weathercode" in df.columns:
        df["condition"] = df["weathercode"].apply(
            lambda value: get_weather_description(int(value)) if pd.notna(value) else "Unknown condition"
        )

    return df.dropna(how="all").reset_index(drop=True)


def filter_dataframe(df):
    filtered = df.copy()

    with st.sidebar:
        st.header("Controls")
        if "city" in filtered.columns:
            cities = sorted(filtered["city"].dropna().unique().tolist())
            selected_cities = st.multiselect("City", cities, default=cities)
            if selected_cities:
                filtered = filtered[filtered["city"].isin(selected_cities)]

        if "time" in filtered.columns and filtered["time"].notna().any():
            min_date = filtered["time"].min().date()
            max_date = filtered["time"].max().date()
            date_range = st.date_input("Date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
            if isinstance(date_range, tuple) and len(date_range) == 2:
                start_date, end_date = date_range
                filtered = filtered[
                    (filtered["time"].dt.date >= start_date)
                    & (filtered["time"].dt.date <= end_date)
                ]

        if "condition" in filtered.columns:
            conditions = sorted(filtered["condition"].dropna().unique().tolist())
            selected_conditions = st.multiselect("Condition", conditions, default=conditions)
            if selected_conditions:
                filtered = filtered[filtered["condition"].isin(selected_conditions)]

    return filtered.reset_index(drop=True)


def metric_card(label, value, helper=None):
    helper_markup = f"<span>{helper}</span>" if helper else ""
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-helper">{helper_markup}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def latest_value(df, column):
    if column not in df.columns or df[column].dropna().empty:
        return None
    return df[column].dropna().iloc[-1]


def format_number(value, suffix="", decimals=1):
    if value is None or pd.isna(value):
        return "N/A"
    return f"{value:.{decimals}f}{suffix}"


def download_excel(df):
    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Weather Data")
    return buffer.getvalue()


def build_forecast(df, target, periods):
    if target not in df.columns:
        return pd.DataFrame()

    forecast_df = df.dropna(subset=[target]).copy()
    if forecast_df.empty:
        return pd.DataFrame()

    forecast_df["step"] = np.arange(len(forecast_df))
    x = forecast_df["step"].to_numpy()
    y = forecast_df[target].to_numpy()

    if len(forecast_df) == 1:
        predictions = np.repeat(y[0], periods)
    else:
        slope, intercept = np.polyfit(x, y, 1)
        future_steps = np.arange(len(forecast_df), len(forecast_df) + periods)
        predictions = slope * future_steps + intercept

    if "time" in forecast_df.columns and forecast_df["time"].notna().any():
        start = forecast_df["time"].max() + pd.Timedelta(days=1)
        dates = pd.date_range(start=start, periods=periods, freq="D")
    else:
        dates = [f"Future {index + 1}" for index in range(periods)]

    return pd.DataFrame({"time": dates, f"predicted_{target}": predictions})


def refresh_from_api():
    with st.spinner("Fetching latest weather data from DataCalc..."):
        raw_df = fetch_weather_data()
        save_raw_data(raw_df, WEATHER_CSV)
        cleaned_df = clean_weather_data(raw_df)
        if validate_data(cleaned_df):
            cleaned_df.to_csv(CLEANED_CSV, index=False)
        st.cache_data.clear()
    st.success("Latest weather data fetched and cleaned.")


def render_header(df, source_name):
    city = df["city"].dropna().iloc[-1] if "city" in df.columns and not df["city"].dropna().empty else "Weather"
    latest_time = "No timestamp"
    if "time" in df.columns and df["time"].notna().any():
        latest_time = df["time"].max().strftime("%d %b %Y, %I:%M %p")

    st.markdown(
        f"""
        <section class="app-hero">
            <div>
                <p class="eyebrow">Data source: {source_name}</p>
                <h1>{city} Weather Intelligence</h1>
                <p class="hero-copy">Monitor current weather patterns, compare trends, inspect records, and export analysis-ready data.</p>
            </div>
            <div class="hero-status">
                <span>Latest record</span>
                <strong>{latest_time}</strong>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_overview(df):
    stats = calculate_statistics(df)
    temp = stats.get("temperature", {})
    wind = stats.get("windspeed", {})

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        metric_card("Records", f"{len(df):,}", "Filtered rows")
    with col2:
        metric_card("Avg temperature", format_number(temp.get("mean"), " C"), "Mean value")
    with col3:
        metric_card("Avg wind speed", format_number(wind.get("mean"), " m/s"), "Mean value")
    with col4:
        metric_card("Weather condition", df["condition"].mode().iloc[0] if "condition" in df.columns and not df.empty else "N/A", "Most common")

    chart_col, side_col = st.columns([2, 1])
    with chart_col:
        st.subheader("Temperature and wind trend")
        if {"time", "temperature", "windspeed"}.issubset(df.columns):
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=df["time"], y=df["temperature"], mode="lines+markers", name="Temperature C"))
            fig.add_trace(go.Scatter(x=df["time"], y=df["windspeed"], mode="lines+markers", name="Wind speed m/s", yaxis="y2"))
            fig.update_layout(
                height=410,
                margin=dict(l=20, r=20, t=20, b=20),
                yaxis=dict(title="Temperature C"),
                yaxis2=dict(title="Wind speed m/s", overlaying="y", side="right"),
                legend=dict(orientation="h", y=1.12),
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Temperature and wind columns are required for this chart.")

    with side_col:
        st.subheader("Snapshot")
        metric_card("Latest temperature", format_number(latest_value(df, "temperature"), " C"))
        metric_card("Latest wind speed", format_number(latest_value(df, "windspeed"), " m/s"))
        if "winddirection" in df.columns:
            metric_card("Latest wind direction", format_number(latest_value(df, "winddirection"), " deg", 0))

    st.subheader("Recent records")
    st.dataframe(df.tail(10).sort_index(ascending=False), use_container_width=True, hide_index=True)


def render_temperature(df):
    st.subheader("Temperature analysis")
    if "temperature" not in df.columns:
        st.warning("Temperature column not available.")
        return

    col1, col2 = st.columns([2, 1])
    with col1:
        x_axis = "time" if "time" in df.columns else df.index
        fig = px.line(df, x=x_axis, y="temperature", markers=True, title=None)
        fig.update_layout(height=430, margin=dict(l=20, r=20, t=20, b=20), yaxis_title="Temperature C")
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        metric_card("Minimum", format_number(df["temperature"].min(), " C"))
        metric_card("Maximum", format_number(df["temperature"].max(), " C"))
        metric_card("Standard deviation", format_number(df["temperature"].std(), " C"))

    st.subheader("Distribution")
    fig = px.histogram(df, x="temperature", nbins=12, color="condition" if "condition" in df.columns else None)
    fig.update_layout(height=360, margin=dict(l=20, r=20, t=20, b=20), xaxis_title="Temperature C")
    st.plotly_chart(fig, use_container_width=True)


def render_wind(df):
    st.subheader("Wind analysis")
    if "windspeed" not in df.columns:
        st.warning("Wind speed column not available.")
        return

    col1, col2 = st.columns([2, 1])
    with col1:
        x_axis = "time" if "time" in df.columns else df.index
        fig = px.bar(df, x=x_axis, y="windspeed", color="condition" if "condition" in df.columns else None)
        fig.update_layout(height=430, margin=dict(l=20, r=20, t=20, b=20), yaxis_title="Wind speed m/s")
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        metric_card("Minimum", format_number(df["windspeed"].min(), " m/s"))
        metric_card("Maximum", format_number(df["windspeed"].max(), " m/s"))
        metric_card("Standard deviation", format_number(df["windspeed"].std(), " m/s"))

    if "winddirection" in df.columns:
        st.subheader("Wind direction")
        fig = px.scatter_polar(
            df.dropna(subset=["winddirection", "windspeed"]),
            r="windspeed",
            theta="winddirection",
            color="windspeed",
            color_continuous_scale="Viridis",
        )
        fig.update_layout(height=420, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig, use_container_width=True)


def render_insights(df):
    st.subheader("Weather insights")
    stats = calculate_statistics(df)
    weather_insights = generate_weather_insights(df, stats)

    col1, col2 = st.columns(2)
    with col1:
        temp = weather_insights.get("temperature_summary")
        if temp:
            st.markdown("#### Temperature")
            metric_card("Average", format_number(temp["average"], " C"))
            metric_card("Range", format_number(temp["range"], " C"))
            metric_card("Trend", temp["trend"])
    with col2:
        wind = weather_insights.get("wind_summary")
        if wind:
            st.markdown("#### Wind")
            metric_card("Average", format_number(wind["average"], " m/s"))
            metric_card("Maximum", format_number(wind["maximum"], " m/s"))
            metric_card("Trend", wind["trend"])

    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    if len(numeric_cols) >= 2:
        st.subheader("Correlation heatmap")
        corr = df[numeric_cols].corr(numeric_only=True)
        fig = px.imshow(corr, text_auto=".2f", color_continuous_scale="RdBu_r", zmin=-1, zmax=1)
        fig.update_layout(height=450, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig, use_container_width=True)


def render_forecasting(df):
    st.subheader("Quick forecast")
    forecast_targets = [column for column in ["temperature", "windspeed"] if column in df.columns]
    if not forecast_targets:
        st.warning("Temperature or wind speed data is required for forecasting.")
        return

    target = st.selectbox("Forecast target", forecast_targets)
    periods = st.slider("Days to forecast", 3, 14, 7)
    forecast_df = build_forecast(df, target, periods)

    if forecast_df.empty:
        st.warning("Not enough data to build a forecast.")
        return

    historical = df[["time", target]].dropna().copy() if "time" in df.columns else df[[target]].dropna().copy()
    if "time" not in historical.columns:
        historical["time"] = np.arange(len(historical))

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=historical["time"], y=historical[target], mode="lines+markers", name="Historical"))
    fig.add_trace(
        go.Scatter(
            x=forecast_df["time"],
            y=forecast_df[f"predicted_{target}"],
            mode="lines+markers",
            name="Forecast",
            line=dict(dash="dash"),
        )
    )
    fig.update_layout(height=430, margin=dict(l=20, r=20, t=20, b=20), yaxis_title=target.title())
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(forecast_df, use_container_width=True, hide_index=True)
    st.caption("This quick forecast uses a simple linear trend and is meant for dashboard demonstration.")


def render_explorer(df):
    st.subheader("Data explorer")
    search = st.text_input("Search table", placeholder="Type city, condition, date, or any value")
    table_df = df.copy()
    if search:
        mask = table_df.astype(str).apply(lambda col: col.str.contains(search, case=False, na=False)).any(axis=1)
        table_df = table_df[mask]

    columns = st.multiselect("Columns", df.columns.tolist(), default=df.columns.tolist())
    if columns:
        table_df = table_df[columns]

    st.dataframe(table_df, use_container_width=True, hide_index=True)

    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            "Download CSV",
            data=table_df.to_csv(index=False),
            file_name="weather_dashboard_data.csv",
            mime="text/csv",
            use_container_width=True,
        )
    with col2:
        st.download_button(
            "Download Excel",
            data=download_excel(table_df),
            file_name="weather_dashboard_data.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )


def main():
    load_styles()
    df, source_name = load_weather_data()

    if df.empty:
        st.warning("No weather data available. Use the DataCalc refresh button after adding a valid API key.")
        if st.button("Fetch from DataCalc"):
            refresh_from_api()
            st.rerun()
        return

    with st.sidebar:
        st.title("Weather Dashboard")
        page = st.radio(
            "Navigation",
            ["Overview", "Temperature", "Wind", "Insights", "Forecasting", "Data Explorer"],
        )
        st.divider()
        if st.button("Fetch latest DataCalc data", use_container_width=True):
            refresh_from_api()
            st.rerun()

    filtered_df = filter_dataframe(df)
    render_header(filtered_df, source_name)

    if filtered_df.empty:
        st.warning("No rows match the selected filters.")
        return

    if page == "Overview":
        render_overview(filtered_df)
    elif page == "Temperature":
        render_temperature(filtered_df)
    elif page == "Wind":
        render_wind(filtered_df)
    elif page == "Insights":
        render_insights(filtered_df)
    elif page == "Forecasting":
        render_forecasting(filtered_df)
    elif page == "Data Explorer":
        render_explorer(filtered_df)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        logger.error(f"Application error: {str(exc)}")
        st.error(f"An error occurred: {str(exc)}")
