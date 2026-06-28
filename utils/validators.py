"""
Validators utility module
Data validation functions
"""
from utils.logger import get_logger

logger = get_logger(__name__)


def validate_temperature(value):
    """Validate temperature value"""
    try:
        temp = float(value)
        if -50 <= temp <= 60:
            return True, temp
        else:
            return False, "Temperature out of expected range"
    except ValueError:
        return False, "Invalid temperature format"


def validate_windspeed(value):
    """Validate wind speed value"""
    try:
        speed = float(value)
        if 0 <= speed <= 150:
            return True, speed
        else:
            return False, "Wind speed out of expected range"
    except ValueError:
        return False, "Invalid wind speed format"
