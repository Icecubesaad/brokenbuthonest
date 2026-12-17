import os

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.mark.parametrize("database_url", [None, "postgresql://127.0.0.1:1/unreachable"])
def test_unavailable_store_fails_closed(monkeypatch, database_url):
    if database_url is None:
        monkeypatch.delenv("DATABASE_URL", raising=False)
    else:
        monkeypatch.setenv("DATABASE_URL", database_url)
    with TestClient(app) as client:
        assert client.get("/health").status_code == 503
        assert client.get("/api/tasks").status_code == 503
        assert client.post("/api/tasks", json={"title": "not saved"}).status_code == 503


def test_tasks_persist_across_app_startups(monkeypatch):
    database_url = os.environ.get("TEST_DATABASE_URL")
    if not database_url:
        pytest.skip("Set TEST_DATABASE_URL to an isolated PostgreSQL database")
    monkeypatch.setenv("DATABASE_URL", database_url)
    task = {"title": "prepare the release", "done": True}
    with TestClient(app) as client:
        assert client.get("/health").json() == {"status": "ok"}
        count = len(client.get("/api/tasks").json())
        response = client.post("/api/tasks", json=task)
        assert response.status_code == 201
        assert response.json() == task
    with TestClient(app) as client:
        response = client.get("/api/tasks")
        assert response.status_code == 200
        assert len(response.json()) == count + 1
        assert response.json()[-1] == task
