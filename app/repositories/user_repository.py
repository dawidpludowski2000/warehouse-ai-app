from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models_tables.user import User


async def get_user_by_email(email: str, db: AsyncSession) -> User | None:
    stmt = select(User).where(User.email == email)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()