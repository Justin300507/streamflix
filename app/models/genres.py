from sqlalchemy import Column, Integer, String

from app.database import Base


class Genres(Base):
    __tablename__ = "genres"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    name = Column(String(100), nullable=False)
