from sqlalchemy.orm import Session

from app.models.favorite import Favorite
from app.schemas.favorite import FavoriteCreate


def create_favorite(db: Session, favorite: FavoriteCreate):

    new_favorite = Favorite(
        user_id=favorite.user_id,
        attraction_id=favorite.attraction_id
    )

    db.add(new_favorite)
    db.commit()
    db.refresh(new_favorite)

    return new_favorite


def get_favorites(db: Session):
    return db.query(Favorite).all()