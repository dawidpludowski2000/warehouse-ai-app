from os.path import defpath

from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.user_dto import UserCreateDTO
from app.models_tables.user import User
from app.security.hashing import Hasher

class UserService:

    @staticmethod
    async def create_user(user_dto: UserCreateDTO, db: AsyncSession) -> User:
        hashed_password = Hasher.hash_password(user_dto.password)

        new_user = User(
            email= user_dto.email,
            hashed_password= hashed_password,
        )

        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)

        return new_user