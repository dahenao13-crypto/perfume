from sqlalchemy import Column, Integer, String, Float, ForeignKey
from app.database.connection import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    brand = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    stock = Column(Integer, default=0)
    type = Column(String)

    __mapper_args__ = {
        "polymorphic_identity": "product",
        "polymorphic_on": type,
    }

    def __repr__(self):
        return f"<Product(name='{self.name}', price={self.price})>"

    def get_product_summary(self) -> str:
        return f"Producto: {self.name} - Marca: {self.brand}"

class Perfume(Product):
    __tablename__ = "perfumes"
    
    # Joined Table Inheritance
    id = Column(Integer, ForeignKey("products.id"), primary_key=True)
    category = Column(String, nullable=False)
    gender = Column(String, nullable=False)
    notes_top = Column(String, nullable=False)
    notes_heart = Column(String, nullable=False)
    notes_base = Column(String, nullable=False)
    description = Column(String)

    __mapper_args__ = {
        "polymorphic_identity": "perfume",
    }

    # Polimorfismo
    def get_product_summary(self) -> str:
        return f"Perfume: {self.name} ({self.gender}) - Notas principales: {self.notes_top}"