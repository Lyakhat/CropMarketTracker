from fastapi import APIRouter, Depends
from typing import List
from sqlalchemy.orm import Session
from app.models.schemas import NewsItem
from app.db.database import get_db
from app.db.models import News

router = APIRouter()

@router.get("/", response_model=List[NewsItem])
async def get_news(db: Session = Depends(get_db)):
    return db.query(News).all()
