import json

from app.models.country import Country


def import_countries(db):

    with open(
        "assets/countries.json",
        encoding="utf-8"
    ) as file:
        countries = json.load(file)

    added = 0

    for item in countries:

        name = item["name"]["common"]
        code = item["cca2"]

        exists = (
            db.query(Country)
            .filter(Country.code == code)
            .first()
        )

        if exists:
            continue

        db.add(
            Country(
                name=name,
                code=code
            )
        )

        added += 1

    db.commit()

    return {
        "imported": added
    }