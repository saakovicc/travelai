from datetime import date

from sqlalchemy import Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Trip(Base):
    __tablename__ = "trips"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    city_id: Mapped[int] = mapped_column(
        ForeignKey("cities.id")
    )

    start_date: Mapped[date] = mapped_column(Date)

    end_date: Mapped[date] = mapped_column(Date)

    budget: Mapped[float]

    travel_style: Mapped[str]

    people_count: Mapped[int]

    status: Mapped[str]

    user = relationship(
        "User",
        back_populates="trips"
    )

    city = relationship(
        "City",
        back_populates="trips"
    )