from fastapi import APIRouter, Depends, HTTPException, Query, Path, status, Response
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.genres import Genres
from app.utils.auth import get_current_user
from typing import Optional

from app.schemas.genre import GenreCreate, GenreUpdate, GenreRead

genre_router = APIRouter()

@genre_router.get("/genres", response_model=dict)
def list_genres(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    query = db.query(Genres)
    if search:
        query = query.filter(Genres.name.ilike(f"%{search}%"))
    total = query.count()
    items = query.offset(offset).limit(limit).all()
    return {"items": items, "total": total}

@genre_router.get("/genres/{genre_id}", response_model=GenreRead)
def get_genre(
    genre_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    genre = db.query(Genres).filter(Genres.id == genre_id).first()
    if not genre:
        raise HTTPException(status_code=404, detail="Not found")
    return genre

@genre_router.post("/genres", response_model=GenreRead, status_code=status.HTTP_201_CREATED)
def create_genre(
    genre_in: GenreCreate,
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    genre = Genres(name=genre_in.name)
    db.add(genre)
    db.commit()
    db.refresh(genre)
    return genre

@genre_router.put("/genres/{genre_id}", response_model=GenreRead)
def update_genre(
    genre_in: GenreUpdate,
    genre_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    genre = db.query(Genres).filter(Genres.id == genre_id).first()
    if not genre:
        raise HTTPException(status_code=404, detail="Not found")
    genre.name = genre_in.name
    db.commit()
    db.refresh(genre)
    return genre

@genre_router.delete("/genres/{genre_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_genre(
    genre_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    genre = db.query(Genres).filter(Genres.id == genre_id).first()
    if not genre:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(genre)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
