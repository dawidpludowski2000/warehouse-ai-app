import enum

from sqlalchemy import Column, Integer, String, ForeignKey, Float, Enum, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base


class StockEventType(str, enum.Enum):
    IN = "IN"
    OUT = "OUT"

class StockEvent(Base):
    __tablename__ = "stock_event"

    id =                Column(Integer, primary_key=True, index=True)
    quantity_change =   Column(Integer, nullable=False)
    event_type =        Column(Enum(StockEventType), nullable=False)
    timestamp =         Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    stock_id =          Column(Integer, ForeignKey("stock.id", ondelete="CASCADE"), nullable=False)
    stock =             relationship("Stock", backref="events")