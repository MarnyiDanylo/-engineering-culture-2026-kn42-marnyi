from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_created_item_is_readable_back():
    storage.clear()

    created = client.post("/items", json={"title": "Перший запис"})
    assert created.status_code == 201
    item_id = created.json()["id"]

    assert client.get("/items").json() != []
    assert client.get(f"/items/{item_id}").json()["title"] == "Перший запис"


def test_partial_update_preserves_other_fields():
    storage.clear()

    created = client.post(
        "/items",
        json={"title": "Лекція з Git", "description": "Вхід вільний", "status": "new"},
    )
    assert created.status_code == 201
    item_id = created.json()["id"]

    updated_status = client.patch(f"/items/{item_id}", json={"status": "in_progress"})
    assert updated_status.status_code == 200
    body = updated_status.json()
    assert body["status"] == "in_progress"
    assert body["title"] == "Лекція з Git"
    assert body["description"] == "Вхід вільний"

    updated_title = client.patch(f"/items/{item_id}", json={"title": "Воркшоп з Git"})
    assert updated_title.status_code == 200
    assert updated_title.json()["title"] == "Воркшоп з Git"
    assert updated_title.json()["status"] == "in_progress"
    assert updated_title.json()["description"] == "Вхід вільний"


def test_update_missing_item_returns_404():
    storage.clear()

    response = client.patch("/items/999", json={"status": "done"})
    assert response.status_code == 404


def test_delete_item_and_repeat_returns_404():
    storage.clear()

    created = client.post("/items", json={"title": "Скасована подія"})
    assert created.status_code == 201
    item_id = created.json()["id"]

    deleted = client.delete(f"/items/{item_id}")
    assert deleted.status_code == 204
    assert client.get("/items").json() == []
    assert client.get(f"/items/{item_id}").status_code == 404

    repeated = client.delete(f"/items/{item_id}")
    assert repeated.status_code == 404


