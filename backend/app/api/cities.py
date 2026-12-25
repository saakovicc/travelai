from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.city_service import import_cities
from app.services.city_service import get_city_details

router = APIRouter(
    prefix="/cities",
    tags=["Cities"]
)


@router.post("/import")
def import_all(
    db: Session = Depends(get_db)
):
    return import_cities(db)

@router.get("/{city_id}/details")
def city_details(
    city_id: int,
    db: Session = Depends(get_db)
):
    return get_city_details(
        db,
        city_id
    )