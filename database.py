"""
Database module for Weather Intelligence Dashboard
Handles all database operations and connections
"""
from sqlalchemy import create_engine, Column, Integer, Float, DateTime, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from config import DATABASE_URL
import datetime

Base = declarative_base()


class WeatherRecord(Base):
    """Weather data model"""
    __tablename__ = "weather_records"
    
    id = Column(Integer, primary_key=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    temperature = Column(Float)
    windspeed = Column(Float)
    humidity = Column(Float)
    pressure = Column(Float)
    condition = Column(String)


def init_database():
    """Initialize database and create tables"""
    engine = create_engine(DATABASE_URL)
    Base.metadata.create_all(engine)
    return engine


def get_session():
    """Get database session"""
    engine = create_engine(DATABASE_URL)
    Session = sessionmaker(bind=engine)
    return Session()
