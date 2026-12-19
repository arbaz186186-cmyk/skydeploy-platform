import pytest
from app.main import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_application_info(client):
    response = client.get("/api/info")

    assert response.status_code == 200
    assert response.json["application"] == "SKYDEPLOY"
    assert response.json["version"] == "1.0.0"
