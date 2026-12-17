from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_get_missing_event_returns_404():
    storage.clear()

    response = client.get("/items/999")

    assert response.status_code == 404


def test_create_event_with_empty_title_returns_422():
    storage.clear()

    response = client.post("/items", json={"title": ""})

    assert response.status_code == 422


def test_filter_and_sort_events_together():
    storage.clear()
    client.post("/items", json={"title": "Перша подія", "status": "new"})
    client.post("/items", json={"title": "Завершена подія", "status": "done"})
    client.post("/items", json={"title": "Друга подія", "status": "new"})

    response = client.get("/items?status=new&sort=-created_at")

    assert response.status_code == 200
    titles = [item["title"] for item in response.json()]
    assert titles == ["Друга подія", "Перша подія"]


def test_too_long_description_returns_422():
    storage.clear()
    too_long = "a" * 2001

    created = client.post("/items", json={"title": "Подія", "description": too_long})
    assert created.status_code == 422

    valid = client.post("/items", json={"title": "Подія", "description": "Короткий опис"})
    item_id = valid.json()["id"]
    updated = client.patch(f"/items/{item_id}", json={"description": too_long})
    assert updated.status_code == 422
