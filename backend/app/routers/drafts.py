from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db, init_db
from app import models, schemas


router = APIRouter(prefix="/drafts", tags=["drafts"])


@router.on_event("startup")
def _startup():
    init_db()


@router.post("/", response_model=schemas.DraftOut, status_code=201)
def create_draft(draft: schemas.DraftCreate, db: Session = Depends(get_db)):
    db_draft = models.Draft(**draft.model_dump())
    db.add(db_draft)
    db.commit()
    db.refresh(db_draft)
    return db_draft


@router.get("/", response_model=List[schemas.DraftOut])
def list_drafts(status: Optional[str] = None, db: Session = Depends(get_db)):
    q = db.query(models.Draft)
    if status:
        q = q.filter(models.Draft.status == status)
    return q.order_by(models.Draft.id.desc()).all()


@router.get("/{draft_id}", response_model=schemas.DraftOut)
def get_draft(draft_id: int, db: Session = Depends(get_db)):
    d = db.query(models.Draft).filter(models.Draft.id == draft_id).first()
    if not d:
        raise HTTPException(status_code=404, detail="Draft not found")
    return d


@router.patch("/{draft_id}", response_model=schemas.DraftOut)
def update_draft(draft_id: int, draft: schemas.DraftCreate, db: Session = Depends(get_db)):
    d = db.query(models.Draft).filter(models.Draft.id == draft_id).first()
    if not d:
        raise HTTPException(status_code=404, detail="Draft not found")
    for k, v in draft.model_dump().items():
        setattr(d, k, v)
    db.commit()
    db.refresh(d)
    return d
