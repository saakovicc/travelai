from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.restaurant import RestaurantCreate
from app.services.restaurant_service import (
    create_restaurant,
    get_restaurants,
    get_restaurants_by_city
)

router = APIRouter(
    prefix="/restaurants",
    tags=["Restaurants"]
)


@router.post("/")
def add_restaurant(
    restaurant: RestaurantCreate,
    db: Session = Depends(get_db)
):
    return create_restaurant(db, restaurant)


@router.get("/")
def all_restaurants(
    db: Session = Depends(get_db)
):
    return get_restaurants(db)


@router.get("/city/{city_id}")
def city_restaurants(
    city_id: int,
    db: Session = Depends(get_db)
):
    return get_restaurants_by_city(db, city_id)