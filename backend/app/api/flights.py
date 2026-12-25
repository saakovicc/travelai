from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.flight import FlightCreate
from app.services.flight_service import *

router = APIRouter(
    prefix="/flights",
    tags=["Flights"]
)


@router.post("/")
def add(
    flight: FlightCreate,
    db: Session = Depends(get_db)
):
    return create_flight(db, flight)


@router.get("/")
def all(
    db: Session = Depends(get_db)
):
    return get_flights(db)