from sqlalchemy.orm import Session

from app.models.trip import Trip
from app.schemas.trip import TripCreate


def create_trip(db: Session, trip: TripCreate):

    new_trip = Trip(
        user_id=trip.user_id,
        city_id=trip.city_id,
        start_date=trip.start_date,
        end_date=trip.end_date
    )

    db.add(new_trip)
    db.commit()
    db.refresh(new_trip)

    return new_trip


def get_trips(db: Session):
    return db.query(Trip).all()