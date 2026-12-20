from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routers import drafts, generate, publish

Base.metadata.create_all(bind=engine)

app = FastAPI(title="TechSikho AI Automation Platform API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(drafts.router)
app.include_router(generate.router)
app.include_router(publish.router)


@app.get("/health")
def health():
    return {"status": "ok"}
