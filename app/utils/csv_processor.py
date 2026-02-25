import pandas as pd
from sqlalchemy.orm import Session
from app.models import Weather
from datetime import datetime

def load_csv_to_db(file_path: str, db: Session):
    df = pd.read_csv(file_path)

    for _, row in df.iterrows():
        weather = Weather(
            date=datetime.strptime(row["date"], "%Y-%m-%d"),
            temperature=row["temperature"],
            humidity=row["humidity"],
            pressure=row["pressure"],
            condition=row["condition"]
        )
        db.add(weather)

    db.commit()