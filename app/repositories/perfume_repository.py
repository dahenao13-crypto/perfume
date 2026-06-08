from sqlalchemy.orm import Session
from app.models.product import Perfume
from app.schemas.perfume_schema import PerfumeCreate, PerfumeUpdate

class PerfumeRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, perfume_id: int):
        return self.db.query(Perfume).filter(Perfume.id == perfume_id).first()

    def get_all(self, skip: int = 0, limit: int = 100):
        return self.db.query(Perfume).offset(skip).limit(limit).all()

    def create(self, perfume_data: PerfumeCreate):
        db_perfume = Perfume(**perfume_data.model_dump())
        self.db.add(db_perfume)
        self.db.commit()
        self.db.refresh(db_perfume)
        return db_perfume

    def update(self, db_perfume: Perfume, perfume_data: PerfumeUpdate):
        update_data = perfume_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_perfume, key, value)
        self.db.commit()
        self.db.refresh(db_perfume)
        return db_perfume

    def delete(self, db_perfume: Perfume):
        self.db.delete(db_perfume)
        self.db.commit()
        return True