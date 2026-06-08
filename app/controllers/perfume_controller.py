from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database.connection import get_db
from app.schemas.perfume_schema import PerfumeCreate, PerfumeUpdate, PerfumeResponse
from app.repositories.perfume_repository import PerfumeRepository
from app.services.external_api_service import ExternalAPIService

router = APIRouter(prefix="/perfumes", tags=["Perfumes"])

@router.post("/", response_model=PerfumeResponse, status_code=status.HTTP_201_CREATED)
def create_perfume(perfume: PerfumeCreate, db: Session = Depends(get_db)):
    repo = PerfumeRepository(db)
    try:
        return repo.create(perfume)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error de base de datos al crear el perfume.")

@router.get("/", response_model=List[PerfumeResponse])
def get_perfumes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    repo = PerfumeRepository(db)
    return repo.get_all(skip, limit)

@router.get("/external", summary="Consulta API externa de fragancias")
async def get_external_data():
    return await ExternalAPIService.fetch_external_perfumes()

@router.get("/{perfume_id}", response_model=PerfumeResponse)
def get_perfume(perfume_id: int, db: Session = Depends(get_db)):
    repo = PerfumeRepository(db)
    perfume = repo.get_by_id(perfume_id)
    if not perfume:
        raise HTTPException(status_code=404, detail="Perfume no encontrado")
    return perfume

@router.put("/{perfume_id}", response_model=PerfumeResponse)
def update_perfume(perfume_id: int, perfume_data: PerfumeUpdate, db: Session = Depends(get_db)):
    repo = PerfumeRepository(db)
    perfume = repo.get_by_id(perfume_id)
    if not perfume:
        raise HTTPException(status_code=404, detail="Perfume no encontrado")
    return repo.update(perfume, perfume_data)

@router.delete("/{perfume_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_perfume(perfume_id: int, db: Session = Depends(get_db)):
    repo = PerfumeRepository(db)
    perfume = repo.get_by_id(perfume_id)
    if not perfume:
        raise HTTPException(status_code=404, detail="Perfume no encontrado")
    repo.delete(perfume)
    return None