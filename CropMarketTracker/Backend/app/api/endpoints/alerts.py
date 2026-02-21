from fastapi import APIRouter, HTTPException, Depends
from typing import List
from sqlalchemy.orm import Session
from app.models.schemas import PriceAlert, PriceAlertResponse
from app.db.database import get_db
from app.db.models import PriceAlert as PriceAlertModel

router = APIRouter()

@router.get("/", response_model=List[PriceAlertResponse])
async def get_alerts(db: Session = Depends(get_db)):
    return db.query(PriceAlertModel).all()

@router.post("/", response_model=PriceAlertResponse)
async def create_alert(alert: PriceAlert, db: Session = Depends(get_db)):
    new_alert = PriceAlertModel(
        crop=alert.crop,
        target_price=alert.target_price,
        condition=alert.condition,
        notify_via=alert.notify_via
    )
    db.add(new_alert)
    db.commit()
    db.refresh(new_alert)
    return new_alert
