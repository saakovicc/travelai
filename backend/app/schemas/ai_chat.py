from pydantic import BaseModel


class AIChatCreate(BaseModel):
    user_id: int
    message: str
    response: str


class AIChatResponse(AIChatCreate):
    id: int

    class Config:
        from_attributes = True