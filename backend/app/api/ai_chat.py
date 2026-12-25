from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.ai_chat import AIChatCreate
from app.services.ai_chat_service import *

router = APIRouter(
    prefix="/chat",
    tags=["AI Chat"]
)


@router.post("/")
def add(
    chat: AIChatCreate,
    db: Session = Depends(get_db)
):
    return create_chat(db, chat)


@router.get("/")
def all(
    db: Session = Depends(get_db)
):
    return get_chats(db)