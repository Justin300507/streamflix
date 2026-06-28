from sqlalchemy import Column, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Ratings(Base):
    __tablename__ = "ratings"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    profile_id = Column(Integer, ForeignKey("profiles.id"), nullable=False)
    content_id = Column(Integer, ForeignKey("contents.id"), nullable=False)
    score = Column(Integer, nullable=False)
    rated_at = Column(DateTime, nullable=False)

    profile = relationship("Profile", lazy="joined")
    content = relationship("Content", lazy="joined")