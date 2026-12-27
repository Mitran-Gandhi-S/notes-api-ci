import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import app, notes


def setup_function():
    notes.clear()


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_get_notes():
    client = app.test_client()
    response = client.get("/notes")

    assert response.status_code == 200
    assert response.json == []


def test_create_note():
    client = app.test_client()
    response = client.post("/notes", json={"content": "Learn Terraform"})

    assert response.status_code == 201
    assert response.json["content"] == "Learn Terraform"


def test_delete_note():
    client = app.test_client()

    created = client.post("/notes", json={"content": "Test note"})
    note_id = created.json["id"]

    response = client.delete(f"/notes/{note_id}")

    assert response.status_code == 200


def test_delete_nonexistent_note():
    client = app.test_client()
    response = client.delete("/notes/999")

    assert response.status_code == 404
