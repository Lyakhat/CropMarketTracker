from fastapi import APIRouter, HTTPException, Depends
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.schemas import CropBase, CropSummary
from app.db.database import get_db
from app.db.models import Crop

router = APIRouter()

@router.get("/", response_model=List[CropBase])
async def get_crops(
    cat: Optional[str] = None, 
    region: Optional[str] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Crop)
    if cat:
        query = query.filter(Crop.cat == cat)
    if region:
        query = query.filter(Crop.region == region)
    if search:
        search_filter = f"%{search}%"
        query = query.filter(Crop.name.ilike(search_filter) | Crop.variety.ilike(search_filter))
    
    crops = query.all()
    
    # Calculate percent change for each crop
    result = []
    for c in crops:
        # Convert SQLAlchemy object to dict to add dynamic field
        crop_dict = {column.name: getattr(c, column.name) for column in c.__table__.columns}
        crop_dict["percent_change"] = round((c.change / c.price) * 100, 2)
        result.append(crop_dict)
        
    return result

@router.get("/summary", response_model=List[CropSummary])
async def get_crop_summary(db: Session = Depends(get_db)):
    summary_crops = ["Wheat", "Maize", "Rice", "Soybean"]
    crops = db.query(Crop).filter(Crop.name.in_(summary_crops)).all()
    return crops

@router.get("/movers", response_model=List[CropBase])
async def get_crop_movers(db: Session = Depends(get_db)):
    crops = db.query(Crop).all()
    
    result = []
    for c in crops:
        crop_dict = {column.name: getattr(c, column.name) for column in c.__table__.columns}
        crop_dict["percent_change"] = round((c.change / c.price) * 100, 2)
        result.append(crop_dict)
    
    sorted_data = sorted(result, key=lambda x: abs(x["percent_change"]), reverse=True)
    return sorted_data[:4]

@router.get("/{name}/history", response_model=List[float])
async def get_crop_history(name: str, db: Session = Depends(get_db)):
    crop = db.query(Crop).filter(Crop.name.ilike(name)).first()
    if not crop:
        raise HTTPException(status_code=404, detail="Crop not found")
    return crop.history or []
