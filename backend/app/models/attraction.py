from sqlalchemy import Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Attraction(Base):
    __tablename__ = "attractions"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(150)
    )

    city_id: Mapped[int] = mapped_column(
        ForeignKey("cities.id")
    )

    description: Mapped[str]

    latitude: Mapped[float]

    longitude: Mapped[float]

    city = relationship(
        "City",
        back_populates="attractions"
    )

    favorites = relationship(
        "Favorite",
        back_populates="attraction",
        cascade="all, delete"
    )