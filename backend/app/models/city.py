from sqlalchemy import String, Integer, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class City(Base):
    __tablename__ = "cities"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(200)
    )

    latitude: Mapped[float] = mapped_column(Float)

    longitude: Mapped[float] = mapped_column(Float)

    population: Mapped[int] = mapped_column(Integer)

    country_id: Mapped[int] = mapped_column(
        ForeignKey("countries.id")
    )

    country = relationship(
        "Country",
        back_populates="cities"
    )

    hotels = relationship(
        "Hotel",
        back_populates="city",
        cascade="all, delete"
    )

    restaurants = relationship(
        "Restaurant",
        back_populates="city",
        cascade="all, delete"
    )

    attractions = relationship(
        "Attraction",
        back_populates="city",
        cascade="all, delete"
    )

    trips = relationship(
        "Trip",
        back_populates="city",
        cascade="all, delete"
    )

    flights = relationship(
        "Flight",
        back_populates="arrival_city",
        cascade="all, delete"
    )