from sqlalchemy.orm import Session

from app.models.restaurant import Restaurant
from app.schemas.restaurant import RestaurantCreate


def create_restaurant(db: Session, restaurant: RestaurantCreate):

    new_restaurant = Restaurant(
        name=restaurant.name,
        city_id=restaurant.city_id,
        latitude=restaurant.latitude,
        longitude=restaurant.longitude,
        rating=restaurant.rating
    )

    db.add(new_restaurant)
    db.commit()
    db.refresh(new_restaurant)

    return new_restaurant


def get_restaurants(db: Session):

    return db.query(Restaurant).all()


def get_restaurants_by_city(db: Session, city_id: int):

    return (
        db.query(Restaurant)
        .filter(Restaurant.city_id == city_id)
        .all()
    )