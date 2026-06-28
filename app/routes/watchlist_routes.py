from fastapi import APIRouter, Depends, HTTPException, Query, Path, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.utils.auth import get_current_user, oauth2_scheme
from app.models.watchlist import Watchlist
from app.models.contents import Content
from app.models.profiles import Profiles
from app.schemas.watchlist import WatchlistCreate, WatchlistUpdate, WatchlistResponse
from typing import Optional

watchlist_router = APIRouter()

@watchlist_router.get("/watchlist", response_model=dict)
def list_watchlist(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    profile_id: int = Query(..., ge=1),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    query = db.query(Watchlist).filter(Watchlist.profile_id == profile_id)
    total = query.count()
    items = query.offset(offset).limit(limit).all()
    return {"items": items, "total": total}

@watchlist_router.get("/watchlist/{watchlist_id}", response_model=WatchlistResponse)
def get_watchlist(
    watchlist_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    obj = db.query(Watchlist).filter(Watchlist.id == watchlist_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Not found")
    return obj

@watchlist_router.post("/watchlist", response_model=WatchlistResponse, status_code=status.HTTP_201_CREATED)
def create_watchlist(
    watchlist_in: WatchlistCreate,
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    profile = db.query(Profiles).filter(Profiles.id == watchlist_in.profile_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    content = db.query(Content).filter(Content.id == watchlist_in.content_id).first()
    if not content:
        raise HTTPException(status_code=404, detail="Content not found")
    obj = Watchlist(**watchlist_in.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@watchlist_router.put("/watchlist/{watchlist_id}", response_model=WatchlistResponse)
def update_watchlist(
    watchlist_in: WatchlistUpdate,
    watchlist_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    obj = db.query(Watchlist).filter(Watchlist.id == watchlist_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Not found")
    for field, value in watchlist_in.dict(exclude_unset=True).items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

@watchlist_router.delete("/watchlist/{watchlist_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_watchlist(
    watchlist_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    obj = db.query(Watchlist).filter(Watchlist.id == watchlist_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(obj)
    db.commit()
    return