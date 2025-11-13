from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.db.base import Base


class Location(Base):
    __tablename__ = "locations"

    id =            Column(Integer, primary_key=True, index=True)
    name =          Column(String(50), nullable=False, unique=False)
    description =   Column(String(255), nullable=True)

    products =      relationship("Product", back_populates="location")