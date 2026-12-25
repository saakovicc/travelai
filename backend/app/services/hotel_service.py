from sqlalchemy.orm import Session

from app.models.hotel import Hotel
from app.schemas.hotel import HotelCreate


def create_hotel(db: Session, hotel: HotelCreate):

    new_hotel = Hotel(
        name=hotel.name,
        city_id=hotel.city_id,
        latitude=hotel.latitude,
        longitude=hotel.longitude,
        rating=hotel.rating
    )

    db.add(new_hotel)
    db.commit()
    db.refresh(new_hotel)

    return new_hotel


def get_hotels(db: Session):

    return db.query(Hotel).all()


def get_hotels_by_city(db: Session, city_id: int):

    return (
        db.query(Hotel)
        .filter(Hotel.city_id == city_id)
        .all()
    )