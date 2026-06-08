from sqlalchemy.orm import Session
from app.models.user import User, Client, Admin
from app.schemas.user_schema import UserCreate, UserUpdate

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, user_id: int):
        return self.db.query(User).filter(User.id == user_id).first()
        
    def get_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first()

    def get_all(self):
        return self.db.query(User).all()

    def create(self, user_data: UserCreate):
        # Simulación de hashing (para fines académicos en esta capa)
        hashed_pw = f"hashed_{user_data.password}"
        
        if user_data.role == 'admin':
            db_user = Admin(username=user_data.username, email=user_data.email, _password_hash=hashed_pw)
        else:
            db_user = Client(username=user_data.username, email=user_data.email, _password_hash=hashed_pw)
            
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    def delete(self, db_user: User):
        self.db.delete(db_user)
        self.db.commit()
        return True