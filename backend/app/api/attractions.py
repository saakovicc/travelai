from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.attraction import AttractionCreate
from app.services.attraction_service import *

router = APIRouter(
    prefix="/attractions",
    tags=["Attractions"]
)


@router.post("/")
def add_attraction(
    attraction: AttractionCreate,
    db: Session = Depends(get_db)
):
    return create_attraction(db, attraction)


@router.get("/")
def get_all(
    db: Session = Depends(get_db)
):
    return get_attractions(db)


@router.get("/city/{city_id}")
def by_city(
    city_id: int,
    db: Session = Depends(get_db)
):
    return get_attractions_by_city(db, city_id)