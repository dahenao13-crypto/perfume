from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_user():
    response = client.post(
        "/api/v1/users/",
        json={
            "username": "johndoe",
            "email": "john@example.com",
            "password": "securepassword123",
            "role": "admin"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["type"] == "admin"
    assert "Administrador" in data["role_description"] # Verifica polimorfismo