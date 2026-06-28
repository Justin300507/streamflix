from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class AdminActionLog(Base):
    __tablename__ = "admin_action_logs"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    admin_user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    action = Column(String(50), nullable=False)
    content_id = Column(Integer, ForeignKey("contents.id"), nullable=True)
    timestamp = Column(DateTime, server_default=func.now(), nullable=False)

    admin_user = relationship("User" )
    content = relationship("Content" )