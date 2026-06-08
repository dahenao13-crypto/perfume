from pydantic import BaseModel, Field, validator
from typing import Optional

class PerfumeBase(BaseModel):
    name: str = Field(..., min_length=2, description="Nombre del perfume")
    brand: str = Field(..., min_length=2)
    price: float = Field(..., gt=0, description="El precio debe ser mayor a 0")
    stock: int = Field(..., ge=0, description="El stock no puede ser negativo")
    category: str
    gender: str
    notes_top: str
    notes_heart: str
    notes_base: str
    description: Optional[str] = None

class PerfumeCreate(PerfumeBase):
    pass

class PerfumeUpdate(PerfumeBase):
    name: Optional[str] = None
    brand: Optional[str] = None
    price: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    category: Optional[str] = None
    gender: Optional[str] = None
    notes_top: Optional[str] = None
    notes_heart: Optional[str] = None
    notes_base: Optional[str] = None

class PerfumeResponse(PerfumeBase):
    id: int
    type: str

    class Config:
        from_attributes = True