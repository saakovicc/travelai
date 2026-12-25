from sqlalchemy import Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Restaurant(Base):
    __tablename__ = "restaurants"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(150)
    )

    city_id: Mapped[int] = mapped_column(
        ForeignKey("cities.id")
    )

    cuisine: Mapped[str] = mapped_column(
        String(100)
    )

    rating: Mapped[float] = mapped_column(Float)

    price_level: Mapped[int]

    city = relationship(
        "City",
        back_populates="restaurants"
    )