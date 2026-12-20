from app.database import Base
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from sqlalchemy.sql import func


class Draft(Base):
    __tablename__ = "drafts"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    tags = Column(String(200), nullable=True)
    seo_title = Column(String(200), nullable=True)
    seo_description = Column(String(300), nullable=True)
    status = Column(String(20), default="draft")
    provider = Column(String(20), default="mock")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


class PublishLog(Base):
    __tablename__ = "publish_logs"
    id = Column(Integer, primary_key=True, index=True)
    draft_id = Column(Integer, nullable=True)
    title = Column(String(200), nullable=False)
    platform = Column(String(100), nullable=False)
    status = Column(String(20), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
