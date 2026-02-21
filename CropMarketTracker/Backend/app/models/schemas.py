from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class CropBase(BaseModel):
    name: str
    variety: str
    cat: str        # Changed from category to cat
    price: float
    change: float
    percent_change: float
    vol: int        # Changed from volume: str to vol: int
    region: str
    outlook: str  # e.g., "Bullish", "Bearish", "Neutral"
    emoji: str
    history: Optional[List[float]] = None # Added for chart data

class CropSummary(BaseModel):
    name: str
    price: float
    change: float
    emoji: str

class NewsItem(BaseModel):
    id: int
    headline: str
    tag: str
    time: str
    type: str  # e.g., "g" (green), "r" (red), "y" (yellow), "b" (blue)
    emoji: str

class WeatherImpact(BaseModel):
    region: str
    temp: str
    description: str
    impact: str  # e.g., "Positive", "Negative", "Neutral"
    type: str    # e.g., "pos", "neg", "neu"
    emoji: str

class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    class Config:
        from_attributes = True

class PriceAlert(BaseModel):
    crop: str
    target_price: float
    condition: str  # "above" or "below"
    notify_via: Optional[str] = "Browser Notification"

class PriceAlertResponse(PriceAlert):
    id: int
    created_at: datetime = Field(default_factory=datetime.now)
    is_active: bool = True
    class Config:
        from_attributes = True
