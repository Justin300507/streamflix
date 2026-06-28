from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models.users import User
from app.models.profiles import Profiles
from app.models.contents import Content
from app.models.genres import Genres
from app.models.content_genres import ContentGenre
from app.utils.auth import get_password_hash, oauth2_scheme

seed_router = APIRouter()

@seed_router.post("/seed")
def seed(
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme),
):
    """Populate the database with demo data for all tables.
    The endpoint is idempotent - existing rows are skipped.
    """
    # ---------- Users ----------
    users_data = [
        {
            "email": "alex.chen@example.com",
            "username": "alexchen",
            "display_name": "Alex Chen",
            "password": "StrongPass123",
        },
        {
            "email": "maria.garcia@example.com",
            "username": "mariagarcia",
            "display_name": "Maria Garcia",
            "password": "StrongPass123",
        },
        {
            "email": "james.kim@example.com",
            "username": "jameskim",
            "display_name": "James Kim",
            "password": "StrongPass123",
        },
        {
            "email": "lina.smith@example.com",
            "username": "linasmith",
            "display_name": "Lina Smith",
            "password": "StrongPass123",
        },
        {
            "email": "omar.nadal@example.com",
            "username": "omarnadal",
            "display_name": "Omar Nadal",
            "password": "StrongPass123",
        },
    ]

    for u in users_data:
        existing = db.query(User).filter(User.email == u["email"]).first()
        if not existing:
            user = User(
                email=u["email"],
                username=u["username"],
                display_name=u["display_name"],
                password_hash=get_password_hash(u["password"]),
            )
            db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()

    # ---------- Profiles ----------
    for u in users_data:
        user = db.query(User).filter(User.email == u["email"]).first()
        if not user:
            continue
        existing_profile = db.query(Profiles).filter(Profiles.user_id == user.id).first()
        if not existing_profile:
            profile = Profiles(user_id=user.id)
            db.add(profile)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()

    # ---------- Genres ----------
    genre_names = ["Action", "Comedy", "Drama", "Sci-Fi", "Documentary"]
    for name in genre_names:
        if not db.query(Genres).filter(Genres.name == name).first():
            db.add(Genres(name=name))
    try:
        db.commit()
    except IntegrityError:
        db.rollback()

    # ---------- Contents ----------
    contents_data = [
        {
            "title": "Space Odyssey",
            "description": "A journey through the cosmos.",
        },
        {
            "title": "Laugh Out Loud",
            "description": "A collection of the best comedy sketches.",
        },
        {
            "title": "Historical Moments",
            "description": "Documentary about pivotal events in history.",
        },
        {
            "title": "Heartfelt Drama",
            "description": "An emotional story of love and loss.",
        },
        {
            "title": "Action Blast",
            "description": "High‑octane action packed with stunts.",
        },
    ]
    for c in contents_data:
        if not db.query(Content).filter(Content.title == c["title"]).first():
            content = Content(title=c["title"], description=c["description"])  # type: ignore[arg-type]
            db.add(content)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()

    # ---------- Content‑Genre Associations ----------
    content_genre_map = {
        "Space Odyssey": ["Sci-Fi", "Action"],
        "Laugh Out Loud": ["Comedy"],
        "Historical Moments": ["Documentary"],
        "Heartfelt Drama": ["Drama"],
        "Action Blast": ["Action"],
    }
    for title, genre_list in content_genre_map.items():
        content = db.query(Content).filter(Content.title == title).first()
        if not content:
            continue
        for genre_name in genre_list:
            genre = db.query(Genres).filter(Genres.name == genre_name).first()
            if not genre:
                continue
            if not db.query(ContentGenre).filter_by(content_id=content.id, genre_id=genre.id).first():
                assoc = ContentGenre(content_id=content.id, genre_id=genre.id)
                db.add(assoc)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()

    return {"detail": "Demo data seeded successfully"}
