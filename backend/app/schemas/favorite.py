from pydantic import BaseModel


class FavoriteCreate(BaseModel):
    user_id: int
    attraction_id: int


class FavoriteResponse(FavoriteCreate):
    id: int

    class Config:
        from_attributes = True