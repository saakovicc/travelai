from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Favorite(Base):
    __tablename__ = "favorites"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    attraction_id: Mapped[int] = mapped_column(
        ForeignKey("attractions.id")
    )

    user = relationship(
        "User",
        back_populates="favorites"
    )

    attraction = relationship(
        "Attraction",
        back_populates="favorites"
    )