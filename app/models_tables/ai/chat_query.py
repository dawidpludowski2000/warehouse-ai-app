from sqlalchemy import Column, Integer, String, DateTime, func
from app.db.base import Base


class ChatQuery(Base):
    """
    Model reprezentujący pojedyncze zapytanie użytkownika do asystenta AI.
    Umożliwia późniejszą analizę, np. najczęściej zadawane pytania.
    """
    __tablename__ = "chat_queries"

    id = Column(Integer, primary_key=True, index=True)
    message = Column(String(500), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
