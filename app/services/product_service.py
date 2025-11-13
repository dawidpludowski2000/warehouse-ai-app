from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.product_dto import ProductCreateDTO, ProductReadDTO, ProductUpdateDTO
from app.models_tables.product import Product
from app.repositories.product_repository import create_product as repo_create_product, \
    get_all_products as repo_get_all_products, update_product as repo_update_product, delete_product as repo_delete_product
from app.schemas.category_dto import CategorySimpleDTO
from app.schemas.location_dto import LocationSimpleDTO

# CREATE
async def create_product(product: ProductCreateDTO, db: AsyncSession) -> Product:

    product = await repo_create_product(product, db)
    return product


# READ ALL
async def get_all_products(db: AsyncSession, name_filter: Optional[str] = None) -> list[ProductReadDTO]:
    products = await repo_get_all_products(db, name_filter)

    return [
        ProductReadDTO(
            id=product.id,
            name=product.name,
            quantity=product.quantity,
            price=product.price,
            category=CategorySimpleDTO.model_validate(product.category),
            location=LocationSimpleDTO.model_validate(product.location)
        )
        for product in products
    ]


# UPDATE
async def update_product(product_id: int, update_data: ProductUpdateDTO, db: AsyncSession) -> ProductReadDTO:
    product = await repo_update_product(product_id, update_data, db)

    category_name = product.category.name if product.category else "Unknown"

    return ProductReadDTO(
        id=product.id,
        name=product.name,
        quantity=product.quantity,
        category_name=category_name
    )


# DELETE
async def delete_product(product_id: int, db: AsyncSession) -> None:
    await repo_delete_product(product_id, db)
