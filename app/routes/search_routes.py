from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.contents import Content
from app.models.genres import Genres
from app.models.content_genres import ContentGenre

search_router = APIRouter()

@search_router.get("/search")
def search(
    title: str | None = Query(None, min_length=1),
    description: str | None = Query(None, min_length=1),
    genre: str | None = Query(None, min_length=1),
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
):
    """Search across contents and genres.
    Optional filters:
        - title: partial match on content title
        - description: partial match on content description
        - genre: partial match on genre name
    Returns a paginated list of matching contents and the total count.
    """
    # Base query joining contents with their genres
    query = (
        db.query(Content)
        .join(ContentGenre, Content.id == ContentGenre.content_id)
        .join(Genres, Genres.id == ContentGenre.genre_id)
    )

    if title:
        query = query.filter(Content.title.ilike(f"%{title}%"))
    if description:
        # Some Content models may use a column named 'description' or 'descriptio'
        # Use getattr to avoid attribute errors if the column name differs.
        description_col = getattr(Content, "description", None) or getattr(Content, "descriptio", None)
        if description_col is None:
            raise HTTPException(status_code=500, detail="Content model lacks a description column")
        query = query.filter(description_col.ilike(f"%{description}%"))
    if genre:
        query = query.filter(Genres.name.ilike(f"%{genre}%"))

    total = query.distinct().count()
    results = query.distinct().offset(offset).limit(limit).all()

    items = []
    for content in results:
        item = {
            "id": content.id,
            "title": content.title,
            "description": getattr(content, "description", None),
        }
        items.append(item)

    return {"items": items, "total": total}
