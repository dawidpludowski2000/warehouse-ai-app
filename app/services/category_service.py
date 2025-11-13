from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from app.schemas.category_dto import CategoryCreateDTO, CategoryReadDTO, CategoryUpdateDTO
from app.repositories import category_repository


# CREATE
async def create_category(category_data: CategoryCreateDTO, db: AsyncSession) -> CategoryReadDTO:
    category = await category_repository.create_category(category_data, db)
    return CategoryReadDTO.model_validate(category)


# READ ALL
async def get_all_categories(db: AsyncSession) -> list[CategoryReadDTO]:
    categories = await category_repository.get_all_categories(db)
    return [CategoryReadDTO.model_validate(cat) for cat in categories]


# READ BY ID
async def get_category_by_id(category_id: int, db: AsyncSession) -> CategoryReadDTO:
    category = await category_repository.get_category_by_id(category_id, db)
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    return CategoryReadDTO.model_validate(category)


# UPDATE
async def update_category(category_id: int, update_data: CategoryUpdateDTO, db: AsyncSession) -> CategoryReadDTO:
    category = await category_repository.update_category(category_id, update_data, db)
    return CategoryReadDTO.model_validate(category)


# DELETE
async def delete_category(category_id: int, db: AsyncSession) -> None:
    await category_repository.delete_category(category_id, db)
