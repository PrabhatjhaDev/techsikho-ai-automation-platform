from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas


router = APIRouter(prefix="/publish", tags=["publish"])


@router.post("/")
def publish(req: schemas.PublishRequest, db: Session = Depends(get_db)):
    draft = db.query(models.Draft).filter(models.Draft.id == req.draft_id).first()
    if not draft:
        raise HTTPException(status_code=404, detail="Draft not found")
    log = models.PublishLog(draft_id=req.draft_id, title=draft.title, platform=req.platform, status="published")
    db.add(log)
    draft.status = "published"
    db.commit()
    return {"status": "published", "platform": req.platform, "title": draft.title}


@router.get("/logs")
def logs(db: Session = Depends(get_db)):
    return db.query(models.PublishLog).order_by(models.PublishLog.id.desc()).all()
