"""
Unit tests for forecasting module
"""
import unittest
import numpy as np
from forecasting import build_temperature_model, build_wind_model


class TestForecasting(unittest.TestCase):
    def setUp(self):
        """Set up test fixtures"""
        self.X = np.array([[1, 2], [2, 3], [3, 4], [4, 5]])
        self.y = np.array([2, 4, 6, 8])
    
    def test_build_temperature_model(self):
        """Test building temperature model"""
        linear, rf = build_temperature_model(self.X, self.y)
        self.assertIsNotNone(linear)
        self.assertIsNotNone(rf)
    
    def test_build_wind_model(self):
        """Test building wind model"""
        linear, rf = build_wind_model(self.X, self.y)
        self.assertIsNotNone(linear)
        self.assertIsNotNone(rf)


if __name__ == "__main__":
    unittest.main()
