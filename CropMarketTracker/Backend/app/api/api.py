from fastapi import APIRouter
from app.api.endpoints import crops, news, weather, alerts, auth

api_router = APIRouter()

api_router.include_router(crops.router, prefix="/crops", tags=["crops"])
api_router.include_router(news.router, prefix="/news", tags=["news"])
api_router.include_router(weather.router, prefix="/weather", tags=["weather"])
api_router.include_router(alerts.router, prefix="/alerts", tags=["alerts"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
