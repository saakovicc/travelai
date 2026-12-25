from sqlalchemy import Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Hotel(Base):
    __tablename__ = "hotels"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(150)
    )

    city_id: Mapped[int] = mapped_column(
        ForeignKey("cities.id")
    )

    stars: Mapped[int]

    rating: Mapped[float] = mapped_column(Float)

    price_per_night: Mapped[float] = mapped_column(Float)

    city = relationship(
        "City",
        back_populates="hotels"
    )