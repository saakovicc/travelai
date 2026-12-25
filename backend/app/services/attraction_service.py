from sqlalchemy.orm import Session

from app.models.attraction import Attraction
from app.schemas.attraction import AttractionCreate


def create_attraction(db: Session, attraction: AttractionCreate):

    new_attraction = Attraction(
        name=attraction.name,
        city_id=attraction.city_id,
        description=attraction.description,
        latitude=attraction.latitude,
        longitude=attraction.longitude
    )

    db.add(new_attraction)
    db.commit()
    db.refresh(new_attraction)

    return new_attraction


def get_attractions(db: Session):
    return db.query(Attraction).all()


def get_attractions_by_city(db: Session, city_id: int):
    return (
        db.query(Attraction)
        .filter(Attraction.city_id == city_id)
        .all()
    )