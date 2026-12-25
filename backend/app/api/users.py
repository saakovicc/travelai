from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.user import UserCreate, UserResponse
from app.services.user_service import create_user, get_users
from app.dependencies import get_current_user
from app.models.user import User
from app.auth.roles import admin_required

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/")
def users():
    return get_users()


@router.post(
    "/register",
    response_model=UserResponse
)
def register(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    return create_user(db, user)

@router.get("/me")
def read_me(
    current_user: User = Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "role": current_user.role
    }

@router.get("/admin")
def admin_panel(
    current_user=Depends(admin_required)
):
    return {
        "message": "Welcome Admin!"
    }