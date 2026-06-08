from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class UserBase(BaseModel):
    username: str = Field(..., min_length=3)
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)
    role: str = Field(..., pattern='^(client|admin)$', description="Debe ser 'client' o 'admin'")

class UserUpdate(BaseModel):
    username: Optional[str] = Field(None, min_length=3)
    email: Optional[EmailStr] = None

class UserResponse(UserBase):
    id: int
    type: str
    role_description: str # Demostrará polimorfismo en la API

    class Config:
        from_attributes = True