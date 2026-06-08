from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database.connection import get_db
from app.schemas.user_schema import UserCreate, UserResponse
from app.repositories.user_repository import UserRepository

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    repo = UserRepository(db)
    existing_user = repo.get_by_email(user.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="El email ya está registrado.")
    
    db_user = repo.create(user)
    # Exponemos el polimorfismo en la respuesta API
    return {
        "id": db_user.id,
        "username": db_user.username,
        "email": db_user.email,
        "type": db_user.type,
        "role_description": db_user.get_role_description()
    }

@router.get("/", response_model=List[UserResponse])
def get_users(db: Session = Depends(get_db)):
    repo = UserRepository(db)
    users = repo.get_all()
    # Construir respuesta mapeando el polimorfismo
    return [{
        "id": u.id,
        "username": u.username,
        "email": u.email,
        "type": u.type,
        "role_description": u.get_role_description()
    } for u in users]

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    repo = UserRepository(db)
    user = repo.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    repo.delete(user)
    return None