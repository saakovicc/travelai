from sqlalchemy.orm import Session

from app.models.ai_chat import AIChat
from app.schemas.ai_chat import AIChatCreate


def create_chat(db: Session, chat: AIChatCreate):

    new_chat = AIChat(
        user_id=chat.user_id,
        message=chat.message,
        response=chat.response
    )

    db.add(new_chat)
    db.commit()
    db.refresh(new_chat)

    return new_chat


def get_chats(db: Session):
    return db.query(AIChat).all()