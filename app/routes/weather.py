from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import crud
from datetime import date

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/weather/date/{date}")
def weather_by_date(date: date, db: Session = Depends(get_db)):
    return crud.get_weather_by_date(db, date)

@router.get("/weather/month/{month}")
def weather_by_month(month: int, db: Session = Depends(get_db)):
    return crud.get_weather_by_month(db, month)

@router.get("/weather/stats/{year}")
def weather_stats(year: int, db: Session = Depends(get_db)):
    return crud.get_monthly_stats(db, year)