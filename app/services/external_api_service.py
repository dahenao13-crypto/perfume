import httpx
from fastapi import HTTPException
from config.settings import get_settings

settings = get_settings()

class ExternalAPIService:
    @staticmethod
    async def fetch_external_perfumes():
        """Consumo genérico de API externa con HTTPX y manejo de errores."""
        url = settings.EXTERNAL_API_URL
        headers = {}
        
        if settings.EXTERNAL_API_KEY:
            # TODO: CONFIGURAR API KEY EN CABECERAS SEGUN LA API REAL
            headers["Authorization"] = f"Bearer {settings.EXTERNAL_API_KEY}"

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, headers=headers, timeout=10.0)
                response.raise_for_status() # Lanza excepción para códigos 4xx/5xx
                
                data = response.json()
                # Validación de respuesta genérica
                if "products" in data:
                    return data["products"]
                return data
                
        except httpx.HTTPStatusError as e:
            raise HTTPException(status_code=e.response.status_code, detail=f"Error API Externa: {e.response.text}")
        except httpx.RequestError as e:
            raise HTTPException(status_code=503, detail=f"No se pudo conectar a la API Externa: {str(e)}")
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error inesperado al procesar API: {str(e)}")