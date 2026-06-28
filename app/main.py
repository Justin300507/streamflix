from app.models.genres import Genre
from fastapi import FastAPI
from app.database import engine, Base

# Import all models so that SQLAlchemy metadata includes them
from app.models.content_genres import *  # noqa: F401
from app.models.genres import *  # noqa: F401
from app.models.profiles import *  # noqa: F401
from app.models.users import *  # noqa: F401
from app.models.contents import *  # noqa: F401
from app.models.watchlist_items import *  # noqa: F401
from app.models.ratings import *  # noqa: F401
from app.models.admin_action_logs import *  # noqa: F401

# Import routers
from app.routes.stats_routes import stats_router
from app.routes.search_routes import search_router
from app.routes.auth_routes import auth_router
from app.routes.seed_routes import seed_router
from app.routes.user_routes import user_router
from app.routes.profile_routes import profile_router
from app.routes.genre_routes import genre_router
from app.routes.watchlist_routes import watchlist_router
from app.routes.content_routes import content_router

app = FastAPI()

# CORS (required for frontend access)
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health endpoint (required for deployment health checks)
@app.get("/health")
def health():
    return {"status": "ok"}

# Create all tables
Base.metadata.create_all(bind=engine)

# Register routers
app.include_router(stats_router)
app.include_router(search_router)
app.include_router(auth_router)
app.include_router(seed_router)
app.include_router(user_router)
app.include_router(profile_router)
app.include_router(genre_router)
app.include_router(watchlist_router)
app.include_router(content_router)
