from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import insert, select
from sqlalchemy.orm import selectinload

from app.models_tables.product import Product
from app.schemas.product_dto import ProductCreateDTO, ProductUpdateDTO
from typing import Optional


async def create_product(product: ProductCreateDTO, db: AsyncSession) -> Product:
    new_product = Product(
        name=product.name,
        quantity=product.quantity,
        price=product.price,
        category_id=product.category_id,
        location_id=product.location_id
    )

    db.add(new_product)
    await db.commit()

    # pobierz produkt ponownie, tym razem z relacjami
    stmt = select(Product).where(Product.id == new_product.id).options(
        selectinload(Product.category),
        selectinload(Product.location)
    )
    result = await db.execute(stmt)
    product_with_relations = result.scalar_one()

    return product_with_relations
#------------------------------------------------------------------------


async def get_all_products(db: AsyncSession, name_filter: Optional[str] = None) -> list[Product]:
    stmt = select(Product).options(
selectinload(Product.category),
        selectinload(Product.location)
    )

    if name_filter:
        stmt = stmt.where(Product.name.ilike(f"%{name_filter}%"))

    result = await db.execute(stmt)
    return result.scalars().all()  #scalars() do pobrania wyników zapytania SQL jako pojedyńczy obiekt, bez owijania w krotki
#------------------------------------------------------------------------


async def update_product(product_id: int, update_data: ProductUpdateDTO, db: AsyncSession) -> Product:
    stmt = select(Product).where(Product.id == product_id)
    result = await db.execute(stmt)
    product = result.scalar_one_or_none()   #scalar_one_or_none()  zwraca dokladnie jeden wynik zapytania, albo None jeśli nic nie znalazło

    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")

    product.quantity = update_data.quantity
    await db.commit()
    await db.refresh(product)

    return product
#------------------------------------------------------------------------


async def delete_product(product_id: int, db: AsyncSession) -> None:
    stmt = select(Product).where(Product.id == product_id)
    result = await db.execute(stmt)
    product = result.scalar_one_or_none()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    await db.delete(product)
    await db.commit()