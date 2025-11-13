import sys
import types
import pytest
from unittest.mock import MagicMock
from sqlalchemy.ext.asyncio import AsyncSession

# ✅ Tworzymy fejkowy moduł openai jeszcze zanim zaimportujemy chat_service
fake_openai = types.ModuleType("openai")
fake_client_instance = MagicMock()
fake_client_instance.chat.completions.create.return_value = MagicMock(
    choices=[MagicMock(message=MagicMock(content="To jest testowa odpowiedź AI."))]
)
fake_openai.OpenAI = MagicMock(return_value=fake_client_instance)
sys.modules["openai"] = fake_openai

from app.services.ai.chat_service import generate_ai_response
from app.models_tables.product import Product
from app.models_tables.category import Category
from app.models_tables.location import Location


@pytest.mark.asyncio
async def test_generate_ai_response(async_db: AsyncSession):
    # Arrange
    category = Category(name="TestCategoryAI")
    location = Location(name="TestLocationAI")
    async_db.add_all([category, location])
    await async_db.commit()
    await async_db.refresh(category)
    await async_db.refresh(location)

    product = Product(
        name="Klawiatura",
        price=150.0,
        quantity=12,
        category_id=category.id,
        location_id=location.id
    )
    async_db.add(product)
    await async_db.commit()

    # Act
    answer = await generate_ai_response("Ile mamy klawiatur?", async_db)

    # Assert
    assert isinstance(answer, str)
    assert "testowa odpowiedź" in answer
