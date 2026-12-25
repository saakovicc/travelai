from pydantic import BaseModel


class FlightCreate(BaseModel):
    company: str
    departure_city_id: int
    arrival_city_id: int
    price: float


class FlightResponse(FlightCreate):
    id: int

    class Config:
        from_attributes = True