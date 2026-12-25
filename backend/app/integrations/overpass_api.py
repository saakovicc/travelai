import requests

URL = "https://overpass-api.de/api/interpreter"


def get_attractions(lat, lon):

    query = f"""
    [out:json][timeout:60];

    (
      node["tourism"](around:5000,{lat},{lon});
      way["tourism"](around:5000,{lat},{lon});
      relation["tourism"](around:5000,{lat},{lon});
    );

    out center;
    """

    response = requests.post(
        URL,
        data=query
    )

    response.raise_for_status()

    return response.json()