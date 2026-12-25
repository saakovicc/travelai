from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.country_service import import_countries

router = APIRouter(
    prefix="/countries",
    tags=["Countries"]
)


@router.post("/import")
def import_all(
    db: Session = Depends(get_db)
):
    return import_countries(db)