"""
Unit tests for data fetcher module
"""
import unittest
from unittest.mock import patch, MagicMock
from data_fetcher import fetch_weather_data


class TestDataFetcher(unittest.TestCase):
    @patch('data_fetcher.requests.post')
    def test_fetch_weather_data(self, mock_post):
        """Test fetching weather data"""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "rows": [
                {"temperature": 25, "windspeed": 10},
                {"temperature": 26, "windspeed": 12}
            ]
        }
        mock_post.return_value = mock_response
        
        df = fetch_weather_data()
        self.assertEqual(len(df), 2)


if __name__ == "__main__":
    unittest.main()
