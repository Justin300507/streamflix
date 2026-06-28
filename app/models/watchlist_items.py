from sqlalchemy import Column, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class WatchlistItem(Base):
    __tablename__ = "watchlist_items"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    profile_id = Column(Integer, ForeignKey("profiles.id"), nullable=False)
    content_id = Column(Integer, ForeignKey("contents.id"), nullable=False)
    added_at = Column(DateTime, server_default=func.now(), nullable=False)

    profile = relationship("Profile" )
    content = relationship("Content" )
