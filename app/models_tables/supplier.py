from sqlalchemy import Column, Integer, String, ForeignKey, Float, Boolean
from sqlalchemy.orm import relationship
from app.db.base import Base


class Supplier(Base):
    __tablename__ = "suppliers"

    id =        Column(Integer, primary_key=True, index=True)
    name =      Column(String(100), nullable=False)
    email =     Column(String(255), nullable=False, unique=True)
    phone =     Column(String(20), nullable=True)
    address =   Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True)
