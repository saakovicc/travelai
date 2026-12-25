from sqlalchemy import Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Flight(Base):
    __tablename__ = "flights"

    id: Mapped[int] = mapped_column(primary_key=True)

    departure_city: Mapped[str] = mapped_column(
        String(100)
    )

    arrival_city_id: Mapped[int] = mapped_column(
        ForeignKey("cities.id")
    )

    airline: Mapped[str] = mapped_column(
        String(100)
    )

    duration: Mapped[str] = mapped_column(
        String(50)
    )

    price: Mapped[float] = mapped_column(Float)

    arrival_city = relationship(
        "City",
        back_populates="flights"
    )