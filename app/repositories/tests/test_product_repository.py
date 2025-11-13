import pytest
from sqlalchemy.ext.asyncio import AsyncSession
from app.models_tables.category import Category
from app.models_tables.location import Location
from app.schemas.product_dto import ProductCreateDTO, ProductUpdateDTO
from app.repositories.product_repository import (
    create_product,
    get_all_products,
    update_product,
    delete_product,
)
from app.models_tables.product import Product


@pytest.mark.asyncio(scope="function")
async def test_create_and_read_product(async_db: AsyncSession):
    category = Category(name="TestCategory")
    location = Location(name="TestLocation")

    async_db.add_all([category, location])
    await async_db.commit()
    await async_db.refresh(category)
    await async_db.refresh(location)

    product_dto = ProductCreateDTO(
        name="TestProduct",
        quantity=10,
        price=99.99,
        category_id=category.id,
        location_id=location.id
    )

    product = await create_product(product_dto, async_db)

    assert product.id is not None
    assert product.name == "TestProduct"
    assert product.category.name == "TestCategory"
    assert product.location.name == "TestLocation"


@pytest.mark.asyncio(scope="function")
async def test_get_all_products(async_db: AsyncSession):
    products = await get_all_products(async_db)
    assert isinstance(products, list)
    for p in products:
        assert isinstance(p, Product)


@pytest.mark.asyncio(scope="function")
async def test_update_product(async_db: AsyncSession):
    category = Category(name="CatUp")
    location = Location(name="LocUp")
    async_db.add_all([category, location])
    await async_db.commit()
    await async_db.refresh(category)
    await async_db.refresh(location)

    product_dto = ProductCreateDTO(
        name="ToUpdate",
        quantity=5,
        price=20.0,
        category_id=category.id,
        location_id=location.id
    )
    product = await create_product(product_dto, async_db)

    update_dto = ProductUpdateDTO(quantity=42)
    updated = await update_product(product.id, update_dto, async_db)
    assert updated.quantity == 42


@pytest.mark.asyncio(scope="function")
async def test_delete_product(async_db: AsyncSession):
    category = Category(name="DelCat")
    location = Location(name="DelLoc")
    async_db.add_all([category, location])
    await async_db.commit()
    await async_db.refresh(category)
    await async_db.refresh(location)

    product_dto = ProductCreateDTO(
        name="DeleteMe",
        quantity=3,
        price=10.0,
        category_id=category.id,
        location_id=location.id
    )
    product = await create_product(product_dto, async_db)

    await delete_product(product.id, async_db)
    res = await async_db.get(Product, product.id)
    assert res is None
