from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.trip import TripCreate
from app.services.trip_service import *

router = APIRouter(
    prefix="/trips",
    tags=["Trips"]
)


@router.post("/")
def add(
    trip: TripCreate,
    db: Session = Depends(get_db)
):
    return create_trip(db, trip)


@router.get("/")
def all(
    db: Session = Depends(get_db)
):
    return get_trips(db)