from sqlalchemy.orm import Session
from app.models import Weather
from sqlalchemy import extract, func

def get_weather_by_date(db: Session, date):
    return db.query(Weather).filter(Weather.date == date).all()

def get_weather_by_month(db: Session, month):
    return db.query(Weather).filter(extract('month', Weather.date) == month).all()

def get_monthly_stats(db: Session, year):
    return db.query(
        extract('month', Weather.date).label("month"),
        func.max(Weather.temperature).label("max_temp"),
        func.min(Weather.temperature).label("min_temp"),
        func.percentile_cont(0.5).within_group(Weather.temperature).label("median_temp")
    ).filter(
        extract('year', Weather.date) == year
    ).group_by("month").all()