from sqlalchemy.ext.asyncio import AsyncSession
from app.models_tables.ai.chat_query import ChatQuery

"""Zapisanie pytań użytkownika do bazy danych"""
async def log_user_query(message: str, db: AsyncSession) -> None:
    new_query = ChatQuery(message=message)
    db.add(new_query)
    await db.commit()
