from fastapi import FastAPI
from app.database.session import engine
from app.database.base import Base

from app.models.user import User
from app.models.country import Country
from app.models.city import City
from app.models.hotel import Hotel
from app.models.attraction import Attraction
from app.models.trip import Trip
from app.models.favorite import Favorite
from app.models.restaurant import Restaurant
from app.models.ai_chat import AIChat
from app.models.flight import Flight

from app.api.users import router as user_router
from app.api.auth import router as auth_router
from app.api.countries import router as country_router
from app.api.cities import router as city_router
from app.api.hotels import router as hotel_router
from app.api.restaurants import router as restaurant_router
from app.api.attractions import router as attraction_router
from app.api.flights import router as flight_router
from app.api.trips import router as trip_router
from app.api.favorites import router as favorite_router
from app.api.ai_chat import router as chat_router

app = FastAPI(
    title="TravelAI",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(user_router)
app.include_router(auth_router)
app.include_router(country_router)
app.include_router(city_router)
app.include_router(hotel_router)
app.include_router(restaurant_router)
app.include_router(attraction_router)
app.include_router(flight_router)
app.include_router(trip_router)
app.include_router(favorite_router)
app.include_router(chat_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to TravelAI!"
    }

@app.get("/health")
def health():
    return {
        "database": "connected"
    }