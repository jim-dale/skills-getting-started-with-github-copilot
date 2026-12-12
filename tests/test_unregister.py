import pytest


def test_unregister_removes_participant(client):
    # Arrange
    email = "student+test@example.com"
    client.post("/activities/Chess%20Club/signup", params={"email": email})

    # Act
    response = client.delete("/activities/Chess%20Club/signup", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Unregistered {email} from Chess Club"}
    participants = client.get("/activities").json()["Chess Club"]["participants"]
    assert participants == ["existing@example.com"]


def test_unregister_removes_historical_duplicates(client, activity_data):
    # Arrange
    email = "student+test@example.com"
    activity_data["Chess Club"]["participants"].extend([email, email])

    # Act
    response = client.delete("/activities/Chess%20Club/signup", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert client.get("/activities").json()["Chess Club"]["participants"] == [
        "existing@example.com"
    ]


@pytest.mark.parametrize(
    ("name", "email", "detail"),
    [
        ("Missing activity", "existing@example.com", "Activity not found"),
        ("Chess Club", "missing@example.com", "Student not signed up for this activity"),
    ],
)
def test_unregister_missing_activity_or_participant(client, name, email, detail):
    # Arrange
    before = client.get("/activities").json()

    # Act
    response = client.delete(f"/activities/{name}/signup", params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": detail}
    assert client.get("/activities").json() == before


def test_unregister_requires_email(client):
    # Arrange
    before = client.get("/activities").json()

    # Act
    response = client.delete("/activities/Chess%20Club/signup")

    # Assert
    assert response.status_code == 422
    assert client.get("/activities").json() == before
