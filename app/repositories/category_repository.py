from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status
from app.models_tables.category import Category
from app.schemas.category_dto import CategoryCreateDTO, CategoryUpdateDTO


async def create_category(category_data: CategoryCreateDTO, db: AsyncSession) -> Category:
    new_category = Category(name=category_data.name)

    db.add(new_category)

    await db.commit()
    await db.refresh(new_category)
    return new_category
#--------------------------------------------------------------------------


async def get_all_categories(db: AsyncSession) -> list[Category]:
    stmt = select(Category)
    result = await db.execute(stmt)
    return result.scalars().all()
#--------------------------------------------------------------------------


async def get_category_by_id(category_id: int, db: AsyncSession) -> Category | None:
    stmt = select(Category).where(Category.id == category_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


#--------------------------------------------------------------------------
async def update_category(category_id: int, update_data: CategoryUpdateDTO, db: AsyncSession) -> Category:
    stmt = select(Category).where(Category.id == category_id)
    result = await db.execute(stmt)
    category = result.scalar_one_or_none()

    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    category.name = update_data.name
    await db.commit()
    await db.refresh(category)
    return category
#--------------------------------------------------------------------------


async def delete_category(category_id: int, db: AsyncSession) -> None:
    stmt = select(Category).where(Category.id == category_id)
    result = await db.execute(stmt)
    category = result.scalar_one_or_none()

    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    await db.delete(category)
    await db.commit()