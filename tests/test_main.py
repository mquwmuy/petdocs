from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_swagger():
    response = client.get("/docs")
    assert response.status_code == 200


def test_pets_without_token():
    response = client.get("/pets/")
    assert response.status_code == 401


def test_documents_without_token():
    response = client.get("/documents/")
    assert response.status_code == 401


def test_admin_without_token():
    response = client.get("/admin/users")
    assert response.status_code == 401


def test_invalid_registration():
    response = client.post("/auth/register", json={
        "email": "incorrect",
        "password": "123"
    })
    assert response.status_code == 422