from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class DraftCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    content: str = Field(min_length=1)
    tags: Optional[str] = Field(max_length=200, default=None)


class DraftOut(BaseModel):
    id: int
    title: str
    content: str
    tags: Optional[str]
    seo_title: Optional[str]
    seo_description: Optional[str]
    status: str
    provider: str
    created_at: datetime
    class Config:
        from_attributes = True


class GenerateRequest(BaseModel):
    topic: str
    tags: Optional[str] = None


class SEORequest(BaseModel):
    title: str
    content: str


class PublishRequest(BaseModel):
    draft_id: int
    platform: str = Field(min_length=1, max_length=100)
