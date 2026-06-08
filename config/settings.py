from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    PROJECT_NAME: str = "PerfumeHub API"
    VERSION: str = "1.0.0"
    DATABASE_URL: str = "sqlite:///./perfumehub.db"
    EXTERNAL_API_URL: str = "https://dummyjson.com/products/category/fragrances"
    EXTERNAL_API_KEY: str = ""

    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()