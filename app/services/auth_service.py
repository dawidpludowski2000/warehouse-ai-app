from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from starlette.status import HTTP_401_UNAUTHORIZED

from app.schemas.user_dto import UserLoginDTO
from app.repositories.user_repository import get_user_by_email
from app.security.hashing import Hasher
from app.security.jwt import JWTHandler


class Login:

    @staticmethod
    async def login_user(login_data: UserLoginDTO, db: AsyncSession) -> str:
        user = await get_user_by_email(login_data.email, db)  #pobieram dane użytkownika po emailu z obiektu modelu User

        if not user:
            raise HTTPException(
                status_code=HTTP_401_UNAUTHORIZED,
                detail="Inbalid email or password"
            )

        if not Hasher.verify_password(login_data.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        token = JWTHandler.create_access_token(data={"sub": user.email})
        return token