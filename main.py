from fastapi import FastAPI
from app.api.routes import api_router
from app.database.connection import Base, engine
from config.settings import get_settings

# Creación de tablas en SQLite
Base.metadata.create_all(bind=engine)

settings = get_settings()

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Sistema de gestión de perfumes - PerfumeHub"
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/", tags=["Health Check"])
def root():
    return {"message": "Bienvenido a la API de PerfumeHub. Navega a /docs para ver la documentación."}