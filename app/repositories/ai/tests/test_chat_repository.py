import pytest
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.ai.chat_repository import get_product_context
from app.models_tables.product import Product
from app.models_tables.category import Category
from app.models_tables.location import Location


@pytest.mark.asyncio
async def test_get_product_context(async_db: AsyncSession):
    category = Category(name="AI-Test-Category")
    location = Location(name="AI-Test-Location")
    async_db.add_all([category, location])
    await async_db.commit()
    await async_db.refresh(category)
    await async_db.refresh(location)

    product = Product(
        name="Laptop",
        price=5000,
        quantity=7,
        category_id=category.id,
        location_id=location.id
    )
    async_db.add(product)
    await async_db.commit()

    # Act
    context = await get_product_context(async_db)

    # Assert
    assert "Laptop" in context
    assert "7" in context
    assert "Stan magazynowy" in context
