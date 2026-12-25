from pydantic import BaseModel


class RestaurantCreate(BaseModel):
    name: str
    city_id: int
    latitude: float
    longitude: float
    rating: float


class RestaurantResponse(BaseModel):
    id: int
    name: str
    city_id: int
    latitude: float
    longitude: float
    rating: float

    class Config:
        from_attributes = True