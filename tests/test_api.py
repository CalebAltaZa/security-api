import pytest
from app import app, API_KEY


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


class TestHealthEndpoint:
    def test_health_returns_200(self, client):
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json == {"status": "ok"}

    def test_health_no_api_key_required(self, client):
        response = client.get("/health")
        assert response.status_code == 200


class TestGetDataEndpoint:
    def test_get_data_without_api_key_returns_401(self, client):
        response = client.get("/api/data")
        assert response.status_code == 401

    def test_get_data_with_wrong_key_returns_401(self, client):
        response = client.get("/api/data", headers={"x-api-key": "wrong-key"})
        assert response.status_code == 401

    def test_get_data_with_correct_key_returns_200(self, client):
        response = client.get("/api/data", headers={"x-api-key": API_KEY})
        assert response.status_code == 200
        data = response.json
        assert data["message"] == "Protected data"
        assert data["course"] == "Security Exercise"
        assert data["status"] == "success"


class TestPostDataEndpoint:
    def test_post_data_without_api_key_returns_401(self, client):
        response = client.post("/api/data")
        assert response.status_code == 401

    def test_post_data_with_correct_key_returns_200(self, client):
        response = client.post("/api/data", headers={"x-api-key": API_KEY})
        assert response.status_code == 200
        assert response.json == {"message": "POST received"}

    def test_post_data_with_wrong_key_returns_401(self, client):
        response = client.post("/api/data", headers={"x-api-key": "wrong-key"})
        assert response.status_code == 401
