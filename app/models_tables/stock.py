from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.db.base import Base


class Stock(Base):
    __tablename__ = "stock"

    id =            Column(Integer, primary_key=True, index=True)
    product_id =    Column(Integer, ForeignKey("products.id", ondelete="CASCADE"), nullable=False)
    location =      Column(String, nullable=False)
    quantity =      Column(Integer, nullable=False, default=0)

    product =       relationship("Product", back_populates="stock")