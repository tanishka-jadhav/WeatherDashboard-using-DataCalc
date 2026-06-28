"""
Unit tests for database module
"""
import unittest
from database import WeatherRecord, init_database, get_session


class TestDatabase(unittest.TestCase):
    def setUp(self):
        """Set up test fixtures"""
        init_database()
    
    def test_database_connection(self):
        """Test database connection"""
        session = get_session()
        self.assertIsNotNone(session)
        session.close()
    
    def test_weather_record_creation(self):
        """Test creating a weather record"""
        session = get_session()
        record = WeatherRecord(
            temperature=25.5,
            windspeed=10.2,
            humidity=60,
            pressure=1013
        )
        session.add(record)
        session.commit()
        self.assertIsNotNone(record.id)
        session.close()


if __name__ == "__main__":
    unittest.main()
