from sqlalchemy.orm import Session

from app.models.flight import Flight
from app.schemas.flight import FlightCreate


def create_flight(db: Session, flight: FlightCreate):

    new_flight = Flight(
        company=flight.company,
        departure_city_id=flight.departure_city_id,
        arrival_city_id=flight.arrival_city_id,
        price=flight.price
    )

    db.add(new_flight)
    db.commit()
    db.refresh(new_flight)

    return new_flight


def get_flights(db: Session):
    return db.query(Flight).all()