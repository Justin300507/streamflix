from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field, EmailStr
from typing import Optional

from app.database import get_db
from app.utils.auth import (
    create_access_token,
    get_password_hash,
    verify_password,
    get_current_user,
    oauth2_scheme,
)
from app.schemas.auth import RegisterRequest, LoginRequest, Token

auth_router = APIRouter()


@auth_router.post("/auth/signup", response_model=RegisterRequest, status_code=status.HTTP_201_CREATED)
def signup(
    payload: RegisterRequest,
    db: Session = Depends(get_db),
):
    # Import inside function to avoid circular imports / duplicate table registration
    from app.models.users import User

    existing_user = db.query(User).filter(User.email == payload.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )

    hashed_password = get_password_hash(payload.password)
    new_user = User(
        email=payload.email,
        password_hash=hashed_password,
        display_name=payload.display_name,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # In a real application, send verification email here.
    return {
        "id": new_user.id,
        "email": new_user.email,
        "display_name": new_user.display_name,
    }


@auth_router.post("/auth/login", response_model=Token)
def login(
    payload: LoginRequest,
    db: Session = Depends(get_db),
):
    from app.models.users import User

    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(data={"sub": user.email})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.id,
        "email": user.email,
        "display_name": getattr(user, "display_name", None),
    }
