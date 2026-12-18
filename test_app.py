
import pytest
import app
import deleteapp


@pytest.fixture(autouse=True)
def reset_data():
    app.notes.clear()
    app.next_id = 1

    deleteapp.notes.clear()
    deleteapp.notes.extend([
        {"id": 1, "text": "Learn Flask API"},
        {"id": 2, "text": "Practice Python"}
    ])


def test_health():
    client = app.app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_get_notes():
    client = app.app.test_client()
    response = client.get("/notes")

    assert response.status_code == 200
    assert response.json == []


def test_post_note():
    client = app.app.test_client()

    response = client.post(
        "/notes",
        json={"text": "Learn GitHub Actions"}
    )

    assert response.status_code == 201
    assert response.json["text"] == "Learn GitHub Actions"


def test_post_empty_note():
    client = app.app.test_client()

    response = client.post(
        "/notes",
        json={"text": ""}
    )

    assert response.status_code == 400


def test_delete_note():
    client = deleteapp.app.test_client()

    response = client.delete("/notes/1")

    assert response.status_code == 200
    assert response.json["message"] == "Note deleted successfully"


def test_delete_nonexistent_note():
    client = deleteapp.app.test_client()

    response = client.delete("/notes/999")

    assert response.status_code == 404
