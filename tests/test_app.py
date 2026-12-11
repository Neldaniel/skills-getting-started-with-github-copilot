import pytest
from fastapi.testclient import TestClient

from src import app as app_module


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(
        app_module,
        "activities",
        {"Chess Club": {"participants": ["student@example.edu"]}},
    )
    return TestClient(app_module.app)


def test_unregister_removes_participant(client):
    response = client.delete(
        "/activities/Chess%20Club/participants",
        params={"email": "student@example.edu"},
    )

    assert response.status_code == 200
    assert response.json() == {"message": "Unregistered student@example.edu from Chess Club"}
    assert app_module.activities["Chess Club"]["participants"] == []


def test_unregister_returns_not_found_for_unknown_participant(client):
    response = client.delete(
        "/activities/Chess%20Club/participants",
        params={"email": "unknown@example.edu"},
    )

    assert response.status_code == 404
    assert response.json() == {"detail": "Participant not found"}


def test_unregister_returns_not_found_for_unknown_activity(client):
    response = client.delete(
        "/activities/Unknown/participants",
        params={"email": "student@example.edu"},
    )

    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}