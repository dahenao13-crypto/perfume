from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_perfume():
    response = client.post(
        "/api/v1/perfumes/",
        json={
            "name": "Acqua Di Gio",
            "brand": "Giorgio Armani",
            "price": 120.50,
            "stock": 50,
            "category": "Cítrico",
            "gender": "Masculino",
            "notes_top": "Lima, Limón",
            "notes_heart": "Notas marinas",
            "notes_base": "Cedro, Almizcle",
            "description": "Fresco y acuático"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Acqua Di Gio"
    assert "id" in data

def test_read_perfumes():
    response = client.get("/api/v1/perfumes/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_price_validation():
    # Precio negativo o cero debería fallar
    response = client.post(
        "/api/v1/perfumes/",
        json={
            "name": "Test Perfume",
            "brand": "Test",
            "price": -10,  # Inválido
            "stock": 5,
            "category": "Test",
            "gender": "Unisex",
            "notes_top": "Test",
            "notes_heart": "Test",
            "notes_base": "Test",
            "description": "Test"
        }
    )
    assert response.status_code == 422 # Error de validación Pydantic