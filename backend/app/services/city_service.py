from pathlib import Path

from sqlalchemy.orm import Session

from app.models.city import City
from app.models.country import Country
from app.models.hotel import Hotel
from app.models.restaurant import Restaurant
from app.models.attraction import Attraction

BASE_DIR = Path(__file__).resolve().parents[3]
FILE = BASE_DIR / "database" / "data" / "cities500.txt"


def import_cities(db: Session):

    countries = {
        country.code: country.id
        for country in db.query(Country).all()
    }

    existing = {
        (city.name, city.country_id)
        for city in db.query(City).all()
    }

    cities_to_insert = []

    added = 0

    with open(FILE, encoding="utf-8") as file:

        for line in file:

            data = line.strip().split("\t")

            if len(data) < 15:
                continue

            name = data[1]

            country_code = data[8]

            country_id = countries.get(country_code)

            if not country_id:
                continue

            key = (name, country_id)

            if key in existing:
                continue

            existing.add(key)

            city = City(
                name=name,
                latitude=float(data[4]),
                longitude=float(data[5]),
                population=int(data[14]),
                country_id=country_id
            )

            cities_to_insert.append(city)

            added += 1

            if len(cities_to_insert) == 5000:

                db.bulk_save_objects(cities_to_insert)

                db.commit()

                cities_to_insert.clear()

                print(f"{added} imported...")

    if cities_to_insert:

        db.bulk_save_objects(cities_to_insert)

        db.commit()

    return {
        "message": f"{added} cities imported."
    }

def get_city_details(db: Session, city_id: int):

    city = (
        db.query(City)
        .filter(City.id == city_id)
        .first()
    )

    if not city:
        return None

    hotels = (
        db.query(Hotel)
        .filter(Hotel.city_id == city_id)
        .all()
    )

    restaurants = (
        db.query(Restaurant)
        .filter(Restaurant.city_id == city_id)
        .all()
    )

    attractions = (
        db.query(Attraction)
        .filter(Attraction.city_id == city_id)
        .all()
    )

    return {
        "city": city,
        "hotels": hotels,
        "restaurants": restaurants,
        "attractions": attractions
    }