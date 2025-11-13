from sqlalchemy.ext.asyncio import AsyncSession
from app.models_tables.ai.ai_message import AIMessage


async def save_ai_message(chat_query_id: int, answer: str, db: AsyncSession) -> AIMessage:
    """
    Zapisuje odpowiedź wygenerowaną przez model AI.
    SRP: tylko operacja INSERT na modelu AIMessage.
    """
    ai_message = AIMessage(chat_query_id=chat_query_id, answer=answer)
    db.add(ai_message)
    await db.commit()
    await db.refresh(ai_message)
    return ai_message
