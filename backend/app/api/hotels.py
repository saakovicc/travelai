from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.hotel import HotelCreate
from app.services.hotel_service import (
    create_hotel,
    get_hotels,
    get_hotels_by_city
)

router = APIRouter(
    prefix="/hotels",
    tags=["Hotels"]
)


@router.post("/")
def add_hotel(
    hotel: HotelCreate,
    db: Session = Depends(get_db)
):
    return create_hotel(db, hotel)


@router.get("/")
def all_hotels(
    db: Session = Depends(get_db)
):
    return get_hotels(db)


@router.get("/city/{city_id}")
def city_hotels(
    city_id: int,
    db: Session = Depends(get_db)
):
    return get_hotels_by_city(db, city_id)