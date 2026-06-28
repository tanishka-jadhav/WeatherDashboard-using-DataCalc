"""
Forecasting module
Builds and manages weather forecasting models
"""
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from utils.logger import get_logger
import joblib
from config import MODELS_DIR

logger = get_logger(__name__)


def build_temperature_model(X, y):
    """
    Build temperature prediction model
    Args:
        X: Feature matrix
        y: Target values
    Returns:
        tuple: (linear_model, random_forest_model)
    """
    try:
        logger.info("Building temperature prediction models...")
        
        linear_model = LinearRegression()
        linear_model.fit(X, y)
        
        rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
        rf_model.fit(X, y)
        
        logger.info("Temperature models built successfully")
        return linear_model, rf_model
        
    except Exception as e:
        logger.error(f"Error building temperature model: {str(e)}")
        raise


def build_wind_model(X, y):
    """
    Build wind speed prediction model
    Args:
        X: Feature matrix
        y: Target values
    Returns:
        tuple: (linear_model, random_forest_model)
    """
    try:
        logger.info("Building wind speed prediction models...")
        
        linear_model = LinearRegression()
        linear_model.fit(X, y)
        
        rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
        rf_model.fit(X, y)
        
        logger.info("Wind models built successfully")
        return linear_model, rf_model
        
    except Exception as e:
        logger.error(f"Error building wind model: {str(e)}")
        raise


def save_model(model, name):
    """Save model to disk"""
    try:
        path = MODELS_DIR / f"{name}.pkl"
        joblib.dump(model, path)
        logger.info(f"Model saved: {path}")
    except Exception as e:
        logger.error(f"Error saving model: {str(e)}")
        raise


def load_model(name):
    """Load model from disk"""
    try:
        path = MODELS_DIR / f"{name}.pkl"
        model = joblib.load(path)
        logger.info(f"Model loaded: {path}")
        return model
    except Exception as e:
        logger.error(f"Error loading model: {str(e)}")
        raise
