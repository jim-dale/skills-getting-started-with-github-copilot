import pytest
from fastapi.testclient import TestClient

import src.app as backend


@pytest.fixture
def activity_data(monkeypatch):
    activities = {
        "Chess Club": {
            "description": "Play chess",
            "schedule": "Fridays",
            "max_participants": 12,
            "participants": ["existing@example.com"],
        },
        "Art Club": {
            "description": "Make art",
            "schedule": "Wednesdays",
            "max_participants": 18,
            "participants": [],
        },
    }
    monkeypatch.setattr(backend, "activities", activities)
    return activities


@pytest.fixture
def client(activity_data):
    with TestClient(backend.app) as client:
        yield client
