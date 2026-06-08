from sqlalchemy import Column, Integer, String
from app.database.connection import Base

# Aplicación de OOP: Clase Base, Herencia, Polimorfismo
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    
    # Encapsulamiento: Convención de variable protegida (SQLAlchemy maneja el mapeo)
    _password_hash = Column("password_hash", String, nullable=False)
    type = Column(String)

    # Configuración para Polimorfismo en SQLAlchemy (Single Table Inheritance)
    __mapper_args__ = {
        "polymorphic_identity": "user",
        "polymorphic_on": type,
    }

    # Método especial
    def __repr__(self):
        return f"<User(username='{self.username}', email='{self.email}')>"

    # Método a sobrescribir
    def get_role_description(self) -> str:
        return "Usuario genérico del sistema"

class Client(User):
    __mapper_args__ = {
        "polymorphic_identity": "client",
    }
    loyalty_points = Column(Integer, default=0)

    # Polimorfismo
    def get_role_description(self) -> str:
        return f"Cliente con {self.loyalty_points} puntos de fidelidad"

class Admin(User):
    __mapper_args__ = {
        "polymorphic_identity": "admin",
    }
    admin_level = Column(Integer, default=1)

    # Polimorfismo
    def get_role_description(self) -> str:
        return f"Administrador nivel {self.admin_level}"