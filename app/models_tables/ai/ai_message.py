from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from app.db.base import Base


class AIMessage(Base):
    """
    Model reprezentujący odpowiedź wygenerowaną przez asystenta AI.
    Pozwala w przyszłości analizować zarówno pytania, jak i odpowiedzi.
    """
    __tablename__ = "ai_messages"

    id = Column(Integer, primary_key=True, index=True)
    chat_query_id = Column(Integer, ForeignKey("chat_queries.id", ondelete="CASCADE"), nullable=False)
    answer = Column(String(1000), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    query = relationship("ChatQuery", backref="ai_messages")
