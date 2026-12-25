from pydantic import BaseModel


class TripCreate(BaseModel):
    user_id: int
    city_id: int
    start_date: str
    end_date: str


class TripResponse(TripCreate):
    id: int

    class Config:
        from_attributes = True