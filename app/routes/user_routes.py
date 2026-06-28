from fastapi import APIRouter, Depends, Query, Path, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import Optional, Dict, Any

from app.database import get_db
from app.models.user import User
from app.utils.auth import get_current_user, get_password_hash
from app.schemas.user import UserCreateIn, UserUpdate, UserRead

user_router = APIRouter()

@user_router.get("/users", response_model=Dict[str, Any])
def list_users(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    search: Optional[str] = Query(None, min_length=1),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(User)
    if search:
        pattern = f"%{search}%"
        query = query.filter((User.email.ilike(pattern)) | (User.username.ilike(pattern)))
    total = query.count()
    users = query.offset(offset).limit(limit).all()
    return {"items": users, "total": total}

@user_router.get("/users/{user_id}", response_model=UserRead)
def get_user(
    user_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    return user

@user_router.post("/users", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(
    user_in: UserCreateIn,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    hashed = get_password_hash(user_in.password)
    new_user = User(
        email=user_in.email,
        username=user_in.username,
        display_name=user_in.display_name,
        password_hash=hashed,
    )
    db.add(new_user)
    try:
        db.commit()
        db.refresh(new_user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="User with this email or username already exists")
    return new_user

@user_router.put("/users/{user_id}", response_model=UserRead)
def update_user(
    user_in: UserUpdate,
    user_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    if user_in.email is not None:
        user.email = user_in.email
    if user_in.username is not None:
        user.username = user_in.username
    if user_in.display_name is not None:
        user.display_name = user_in.display_name
    if user_in.password is not None:
        user.password_hash = get_password_hash(user_in.password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@user_router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(user)
    db.commit()
    return None