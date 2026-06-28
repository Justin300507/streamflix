from fastapi import APIRouter, Depends, HTTPException, Query, Path
from sqlalchemy.orm import Session, selectinload
from typing import List, Optional
from app.database import get_db
from app.models.content import Content
from app.models.content_genres import ContentGenre
from app.models.genres import Genres
from app.utils.auth import get_current_user
from app.schemas.content import ContentCreate, ContentUpdate, ContentOut

content_router = APIRouter()


def _require_admin(user: "User"):
    if getattr(user, "role", None) != "admin":
        raise HTTPException(status_code=403, detail="Admin privileges required")


@content_router.get("/contents")
def list_contents(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    search: Optional[str] = Query(None),
    genre_id: Optional[int] = Query(None),
    sort: Optional[str] = Query("popularity"),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user)
):
    query = db.query(Content)
    if search:
        query = query.filter(Content.title.ilike(f"%{search}%"))
    if genre_id:
        query = query.join(ContentGenre).filter(ContentGenre.genre_id == genre_id)
    if sort == "popularity":
        if hasattr(Content, "popularity"):
            query = query.order_by(Content.popularity.desc())
        else:
            query = query.order_by(Content.id.desc())
    else:
        query = query.order_by(Content.id)
    total = query.count()
    items = query.offset(offset).limit(limit).all()
    return {"items": [ContentOut.from_orm(item) for item in items], "total": total}


@content_router.get("/contents/{content_id}")
def get_content(
    content_id: int = Path(...),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user)
):
    content = (
        db.query(Content)
        .filter(Content.id == content_id)
        .first()
    )
    if not content:
        raise HTTPException(status_code=404, detail="Not found")
    return ContentOut.from_orm(content)


@content_router.post("/contents", status_code=201)
def create_content(
    content_in: ContentCreate,
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user)
):
    _require_admin(current_user)
    new_content = Content(title=content_in.title, description=content_in.description)
    db.add(new_content)
    db.flush()
    if content_in.genre_ids:
        for gid in content_in.genre_ids:
            db.add(ContentGenre(content_id=new_content.id, genre_id=gid))
    db.commit()
    db.refresh(new_content)
    return ContentOut.from_orm(new_content)


@content_router.put("/contents/{content_id}")
def update_content(
    content_in: ContentUpdate,
    content_id: int = Path(...),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user)
):
    _require_admin(current_user)
    content = db.query(Content).filter(Content.id == content_id).first()
    if not content:
        raise HTTPException(status_code=404, detail="Not found")
    if content_in.title is not None:
        content.title = content_in.title
    if content_in.description is not None:
        content.description = content_in.description
    if content_in.genre_ids is not None:
        db.query(ContentGenre).filter(ContentGenre.content_id == content_id).delete()
        for gid in content_in.genre_ids:
            db.add(ContentGenre(content_id=content_id, genre_id=gid))
    db.commit()
    db.refresh(content)
    return ContentOut.from_orm(content)


@content_router.delete("/contents/{content_id}", status_code=204)
def delete_content(
    content_id: int = Path(...),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user)
):
    _require_admin(current_user)
    content = db.query(Content).filter(Content.id == content_id).first()
    if not content:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(content)
    db.commit()
    return
