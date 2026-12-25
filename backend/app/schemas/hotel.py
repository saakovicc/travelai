from pydantic import BaseModel


class HotelCreate(BaseModel):
    name: str
    city_id: int
    latitude: float
    longitude: float
    rating: float


class HotelResponse(BaseModel):
    id: int
    name: str
    city_id: int
    latitude: float
    longitude: float
    rating: float

    class Config:
        from_attributes = True