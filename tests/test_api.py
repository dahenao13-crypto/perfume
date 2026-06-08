from fastapi.testclient import TestClient
from main import app
import pytest

client = TestClient(app)

@pytest.mark.asyncio
async def test_external_api_endpoint():
    # Solo comprueba que el endpoint responda, el servicio HTTPX maneja el resto
    response = client.get("/api/v1/perfumes/external")
    # Dependiendo del estado de internet, podría ser 200 o 503
    assert response.status_code in [200, 503]