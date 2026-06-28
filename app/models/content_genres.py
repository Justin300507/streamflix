from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class ContentGenre(Base):
    __tablename__ = "content_genres"
    __table_args__ = {"extend_existing": True}

    content_id = Column(Integer, ForeignKey("contents.id"), primary_key=True, nullable=False)
    genre_id = Column(Integer, ForeignKey("genres.id"), primary_key=True, nullable=False)

    # Relationships to enable joinedload
    content = relationship("Content" )
    genre = relationship("Genre" )
