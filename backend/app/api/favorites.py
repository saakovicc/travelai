from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.favorite import FavoriteCreate
from app.services.favorite_service import *

router = APIRouter(
    prefix="/favorites",
    tags=["Favorites"]
)


@router.post("/")
def add(
    favorite: FavoriteCreate,
    db: Session = Depends(get_db)
):
    return create_favorite(db, favorite)


@router.get("/")
def all(
    db: Session = Depends(get_db)
):
    return get_favorites(db)