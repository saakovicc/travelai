from pydantic import BaseModel


class AttractionCreate(BaseModel):
    name: str
    city_id: int
    description: str
    latitude: float
    longitude: float


class AttractionResponse(BaseModel):
    id: int
    name: str
    city_id: int
    description: str
    latitude: float
    longitude: float

    class Config:
        from_attributes = True