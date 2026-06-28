"""
Unit tests for analytics module
"""
import unittest
import pandas as pd
from analytics import calculate_statistics, generate_insights


class TestAnalytics(unittest.TestCase):
    def setUp(self):
        """Set up test fixtures"""
        self.df = pd.DataFrame({
            'temperature': [20, 22, 24, 26, 28],
            'windspeed': [5, 8, 10, 12, 15]
        })
    
    def test_calculate_statistics(self):
        """Test statistics calculation"""
        stats = calculate_statistics(self.df)
        self.assertIn('temperature', stats)
        self.assertIn('mean', stats['temperature'])
    
    def test_generate_insights(self):
        """Test insight generation"""
        stats = calculate_statistics(self.df)
        insights = generate_insights(self.df, stats)
        self.assertIsNotNone(insights)


if __name__ == "__main__":
    unittest.main()
