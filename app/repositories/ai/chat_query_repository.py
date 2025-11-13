from sqlalchemy.ext.asyncio import AsyncSession
from app.models_tables.ai.chat_query import ChatQuery


async def save_chat_query(message: str, db: AsyncSession) -> ChatQuery:
    """
    Zapisuje pojedyncze pytanie użytkownika do tabeli chat_queries.
    SRP: wyłącznie operacja INSERT na modelu ChatQuery.
    """
    query = ChatQuery(message=message)
    db.add(query)
    await db.commit()
    await db.refresh(query)
    return query
