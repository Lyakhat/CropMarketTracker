from app.db.database import SessionLocal, engine, Base
from app.db.models import Crop, News, WeatherImpact
from app.db.mock_data import CROPS_DATA, NEWS_DATA, WEATHER_DATA

def init_db():
    print("Creating tables...")
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    
    # Check if data already exists
    if db.query(Crop).first():  # <-- changed from .any() to .first()
        print("Database already seeded.")
        db.close()
        return

    print("Seeding database...")

    # Seed Crops
    for crop_data in CROPS_DATA:
        db.add(Crop(**crop_data))
    
    # Seed News
    for news_data in NEWS_DATA:
        db.add(News(**news_data))
    
    # Seed Weather
    for weather_data in WEATHER_DATA:
        db.add(WeatherImpact(**weather_data))
    
    db.commit()
    db.close()
    print("Database initialization complete.")

if __name__ == "__main__":
    init_db()