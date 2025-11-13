from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.security.auth_dependencies import get_current_user
from app.models_tables.user import User
from app.schemas.category_dto import CategoryCreateDTO, CategoryReadDTO, CategoryUpdateDTO
from app.services import category_service

router = APIRouter(
    prefix="/categories",
    tags=["categories"]
)

# CREATE
@router.post("/create", response_model=CategoryReadDTO, status_code=status.HTTP_201_CREATED)
async def create_category(
    category_data: CategoryCreateDTO,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await category_service.create_category(category_data, db)
#-------------------------------------------------------------------



# READ ALL
@router.get("/read_all", response_model=list[CategoryReadDTO])
async def read_all_categories(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await category_service.get_all_categories(db)
#-------------------------------------------------------------------



# READ BY ID
@router.get("/read/{id}", response_model=CategoryReadDTO)
async def read_category_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await category_service.get_category_by_id(id, db)
#-------------------------------------------------------------------


# UPDATE
@router.put("/update/{id}", response_model=CategoryReadDTO)
async def update_category_by_id(
    id: int,
    update_data: CategoryUpdateDTO,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await category_service.update_category(id, update_data, db)
#-------------------------------------------------------------------



# DELETE
@router.delete("/delete/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_category_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    await category_service.delete_category(id, db)
