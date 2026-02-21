from fastapi import APIRouter, Depends
from typing import List
from sqlalchemy.orm import Session
from app.models.schemas import WeatherImpact
from app.db.database import get_db
from app.db.models import WeatherImpact as WeatherImpactModel

router = APIRouter()

@router.get("/", response_model=List[WeatherImpact])
async def get_weather_impact(db: Session = Depends(get_db)):
    return db.query(WeatherImpactModel).all()
