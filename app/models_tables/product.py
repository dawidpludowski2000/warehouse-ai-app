from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.db.base import Base

class Product(Base):
    __tablename__ = "products"

    id =            Column(Integer, primary_key=True, index=True)
    name =          Column(String(100), nullable=False, unique=True)
    description =   Column(String(255), nullable=True)
    price =         Column(Float, nullable=False)
    quantity =      Column(Integer, nullable=False, default=0)


    category_id =   Column(Integer, ForeignKey("categories.id"), nullable=False)
    category =      relationship("Category", back_populates="products")

    location_id =   Column(Integer, ForeignKey("locations.id"), )
    location =      relationship("Location", back_populates="products")

    stock =         relationship("Stock", back_populates="product", uselist=False)
