from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.users import User as UserModel
from app.models.profiles import Profiles
from app.models.contents import Content
from app.models.genres import Genres
from app.utils.auth import get_current_user

stats_router = APIRouter()

@stats_router.get("/stats/summary")
def get_summary(
    db: Session = Depends(get_db),
    current_user: "UserModel" = Depends(get_current_user)
):
    total_users = db.query(UserModel).count()
    total_profiles = db.query(Profiles).count()
    total_contents = db.query(Content).count()
    total_genres = db.query(Genres).count()
    return {
        "total_users": total_users,
        "total_profiles": total_profiles,
        "total_contents": total_contents,
        "total_genres": total_genres,
    }
