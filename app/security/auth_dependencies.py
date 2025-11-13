from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer  #klasa dostarczana przez FastAPI, która wyciąga token z żądania
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.models_tables.user import User
from app.repositories.user_repository import get_user_by_email
from app.security.jwt import JWTHandler


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login", auto_error=False)


async def get_current_user(
        token: str = Depends(oauth2_scheme),
        db: AsyncSession = Depends(get_db)
) -> User:
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )



    payload = JWTHandler.decode_access_token(token)
    email: str = payload.get("sub")
    if email is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token: no subject",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user = await get_user_by_email(email=email, db=db)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return user