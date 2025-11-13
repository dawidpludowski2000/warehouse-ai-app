
from datetime import datetime, timedelta
from starlette.status import HTTP_401_UNAUTHORIZED

from app.config import settings
from fastapi import HTTPException, status
from jose import JWTError, jwt

#Generowanie dostępowego tokena JWT dla danego użytkownika
class JWTHandler:
    @staticmethod
    def create_access_token(data: dict, expires_delta: timedelta) -> str:
        to_encode = data.copy()
        expire = datetime.utcnow() + expires_delta
        to_encode.update({"exp": expire})

        encoded_jwt = jwt.encode(
            to_encode,
            settings.JWT_SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM
        )
        return encoded_jwt

    @staticmethod
    def decode_access_token(token: str) -> dict:
        try:
            payload = jwt.decode(
                token,
                settings.JWT_SECRET_KEY,
                algorithms=[settings.JWT_ALGORITHM]      #Wymaga listy dopuszczalnych algorytmów, nie jednego stringa
            )
            return payload

        except JWTError:
            raise HTTPException(
                status_code=HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired token",
                headers={"WWW-Authenticate": "Bearer"},
            )
