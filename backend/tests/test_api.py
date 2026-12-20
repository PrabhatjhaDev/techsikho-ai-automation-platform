import os
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal, engine, Base


@pytest.fixture(scope="module")
def client():
    db_path = os.path.join(os.path.dirname(__file__), "..", "app", "data", "techsikho.db")
    engine.dispose()
    if os.path.exists(db_path):
        os.remove(db_path)
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
    engine.dispose()
    Base.metadata.drop_all(bind=engine)


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200


def test_create_and_list_draft(client):
    r = client.post("/drafts/", json={"title": "FastAPI Intro", "content": "Body", "tags": "api"})
    assert r.status_code == 201, r.text
    assert r.json()["title"] == "FastAPI Intro"
    r2 = client.get("/drafts/")
    assert len(r2.json()) >= 1


def test_get_draft(client):
    r = client.get("/drafts/1")
    assert r.status_code == 200
    assert r.json()["id"] == 1


def test_update_draft(client):
    r = client.patch("/drafts/1", json={"title": "Updated", "content": "New body", "tags": "web"})
    assert r.status_code == 200
    assert r.json()["title"] == "Updated"


def test_generate_blog(client):
    r = client.post("/generate/blog", json={"topic": "Python Dataclasses", "tags": "python"})
    assert r.status_code == 200, r.text
    j = r.json()
    assert j["provider"] == "mock"
    assert "Dataclasses" in j["title"]


def test_seo(client):
    r = client.post("/generate/seo", json={"title": "Python", "content": "Learning Python"})
    assert r.status_code == 200
    assert "seo_title" in r.json()


def test_publish(client):
    r = client.post("/publish/", json={"draft_id": 1, "platform": "blog"})
    assert r.status_code == 200
    assert r.json()["status"] == "published"
    r2 = client.get("/publish/logs")
    assert len(r2.json()) >= 1
