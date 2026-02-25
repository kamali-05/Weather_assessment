from sqlalchemy import Column, Integer, Float, String, Date
from app.database import Base

class Weather(Base):
    __tablename__ = "weather"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, index=True)
    temperature = Column(Float)
    humidity = Column(Float)
    pressure = Column(Float)
    condition = Column(String)