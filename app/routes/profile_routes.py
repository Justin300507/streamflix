from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional

from app.database import get_db
from app.models.profiles import Profiles
from app.utils.auth import get_current_user
from app.schemas.profile import ProfileCreate, ProfileUpdate, ProfileRead

profile_router = APIRouter()

# ---------- Endpoints ----------
@profile_router.get("/profiles")
def list_profiles(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    query = db.query(Profiles).filter(Profiles.user_id == current_user.id)
    if search:
        query = query.filter(Profiles.name.ilike(f"%{search}%"))
    total = query.count()
    items = query.offset(offset).limit(limit).all()
    return {
        "items": [ProfileRead.from_orm(item) for item in items],
        "total": total,
    }

@profile_router.get("/profiles/{profile_id}")
def get_profile(
    profile_id: int,
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    profile = (
        db.query(Profiles)
        .filter(Profiles.id == profile_id, Profiles.user_id == current_user.id)
        .first()
    )
    if not profile:
        raise HTTPException(status_code=404, detail="Not found")
    return ProfileRead.from_orm(profile)

@profile_router.post("/profiles", status_code=201)
def create_profile(
    profile_in: ProfileCreate,
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    profile = Profiles(**profile_in.dict(), user_id=current_user.id)
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return ProfileRead.from_orm(profile)

@profile_router.put("/profiles/{profile_id}")
def update_profile(
    profile_id: int,
    profile_in: ProfileUpdate,
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    profile = (
        db.query(Profiles)
        .filter(Profiles.id == profile_id, Profiles.user_id == current_user.id)
        .first()
    )
    if not profile:
        raise HTTPException(status_code=404, detail="Not found")
    for field, value in profile_in.dict(exclude_unset=True).items():
        setattr(profile, field, value)
    db.commit()
    db.refresh(profile)
    return ProfileRead.from_orm(profile)

@profile_router.delete("/profiles/{profile_id}", status_code=204)
def delete_profile(
    profile_id: int,
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    profile = (
        db.query(Profiles)
        .filter(Profiles.id == profile_id, Profiles.user_id == current_user.id)
        .first()
    )
    if not profile:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(profile)
    db.commit()
    return
