from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.auth.hash import hash_password
from app.models.user import User
from app.schemas.user import UserCreate
import re

def get_users():
    return {
        "message": "Users endpoint works!"
    }

def create_user(db: Session, user: UserCreate):

    # Provera da li email već postoji
    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already exists."
        )

    #Provera da li unsername već postoji
    existing_username = db.query(User).filter(
        User.username == user.username
    ).first()

    if existing_username:
        raise HTTPException(
            status_code=400,
            detail="Username already exists."
        )
    
    #Provera lozinke
    validate_password(user.password)

    # Kreiranje novog korisnika
    new_user = User(
        username=user.username,
        email=user.email,
        hashed_password=hash_password(user.password),
        role="user"
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def validate_password(password: str):

    if len(password) < 8:
        raise HTTPException(
            status_code=400,
            detail="Password must have at least 8 characters."
        )

    if not re.search(r"[A-Z]", password):
        raise HTTPException(
            status_code=400,
            detail="Password must contain one uppercase letter."
        )

    if not re.search(r"[a-z]", password):
        raise HTTPException(
            status_code=400,
            detail="Password must contain one lowercase letter."
        )

    if not re.search(r"\d", password):
        raise HTTPException(
            status_code=400,
            detail="Password must contain one number."
        )