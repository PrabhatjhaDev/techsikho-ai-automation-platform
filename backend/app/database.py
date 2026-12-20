from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./app/data/techsikho.db")
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        existing = db.query(__import__('app.models', fromlist=['Draft']).Draft).count()
        if existing == 0:
            from app import models
            samples = [
                ("Getting Started with FastAPI", "A beginner's guide to building APIs with FastAPI.", "fastapi,python,web"),
                ("Understanding IoT Sensors", "How temperature and humidity sensors work in smart homes.", "iot,sensors,hardware"),
            ]
            for title, content, tags in samples:
                db.add(models.Draft(title=title, content=content, tags=tags, status="draft"))
            db.commit()
    finally:
        db.close()
