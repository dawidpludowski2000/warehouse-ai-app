from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import timedelta

from app.schemas.user_dto import UserLoginDTO, UserReadDTO, UserCreateDTO
from app.db.session import get_db
from app.security.jwt import JWTHandler
from app.security.hashing import Hasher
from app.repositories.user_repository import get_user_by_email
from app.services.user_service import UserService

   #prefix, automatyczne dodanie /auth do adresu, tags, automatyczne grupowanie w dokumentacji, do Users
router = APIRouter(prefix="/auth",
                   tags=["Users"])

@router.post("/register", response_model= UserReadDTO, status_code=status.HTTP_201_CREATED)
async def register_user(
        user_dto: UserCreateDTO,
        db: AsyncSession = Depends(get_db)
):

    user = await UserService.create_user(user_dto, db)
    return user


@router.post("/login", response_model=dict)
async def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db)
):
    user = await get_user_by_email(form_data.username, db)
    if not user or not Hasher.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    access_token_expires = timedelta(minutes=30)
    token = JWTHandler.create_access_token(
        data={"sub": user.email},
        expires_delta=access_token_expires
    )
    return {"access_token": token, "token_type": "bearer"}