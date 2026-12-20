from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional

from app.database import get_db
from app import models, schemas
from app.services.ai_service import AIService


router = AIService()  # placeholder replaced below
router = APIRouter(prefix="/generate", tags=["generate"])


@router.post("/blog")
async def generate_blog(req: schemas.GenerateRequest, db: Session = Depends(get_db)):
    svc = AIService()
    result = await svc.generate_blog(req.topic, req.tags or "")
    draft = models.Draft(
        title=result["title"],
        content=result["content"],
        tags=req.tags,
        status="draft",
        provider=result["provider"],
    )
    db.add(draft)
    db.commit()
    db.refresh(draft)
    return draft


@router.post("/seo")
async def seo(req: schemas.SEORequest):
    svc = AIService()
    result = await svc.optimize_seo(req.title, req.content)
    return result
