from sqlalchemy import Column, Integer, String, Float, JSON, DateTime, Boolean
from .database import Base
from datetime import datetime

class Crop(Base):
    __tablename__ = "crops"

    id = Column(Integer, primary_key=True, index=True)
    emoji = Column(String(10))
    name = Column(String(100), index=True)
    variety = Column(String(100))
    cat = Column(String(50))
    region = Column(String(50))
    price = Column(Float)
    change = Column(Float)
    vol = Column(Integer)
    outlook = Column(String(20))
    history = Column(JSON)

class News(Base):
    __tablename__ = "news"

    id = Column(Integer, primary_key=True, index=True)
    emoji = Column(String(10))
    type = Column(String(10))
    headline = Column(String(500))
    time = Column(String(50))
    tag = Column(String(50))

class WeatherImpact(Base):
    __tablename__ = "weather_impact"

    id = Column(Integer, primary_key=True, index=True)
    region = Column(String(50))
    emoji = Column(String(10))
    temp = Column(String(20))
    description = Column(String(100))
    type = Column(String(10))
    impact = Column(String(100))

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    email = Column(String(100), unique=True, index=True)
    hashed_password = Column(String(200))

class PriceAlert(Base):
    __tablename__ = "price_alerts"

    id = Column(Integer, primary_key=True, index=True)
    crop = Column(String(100))
    target_price = Column(Float)
    condition = Column(String(20)) # "above" or "below"
    notify_via = Column(String(50)) # "Browser", "Email", "SMS"
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)
    user_id = Column(Integer) # For simplification, just storing ID for now
