from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Country(Base):
    __tablename__ = "countries"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True
    )

    code: Mapped[str] = mapped_column(
        String(5),
        unique=True
    )

    cities = relationship(
        "City",
        back_populates="country",
        cascade="all, delete"
    )