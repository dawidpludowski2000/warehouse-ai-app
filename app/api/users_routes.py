from fastapi import APIRouter, Depends
from app.schemas.user_dto import UserReadDTO
from app.models_tables.user import User
from app.security.auth_dependencies import get_current_user

router = APIRouter(
    prefix="/users",
    tags=["Users"])

@router.get("/me", response_model=UserReadDTO)
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user