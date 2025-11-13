from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models_tables.product import Product


async def get_product_context(db: AsyncSession) -> str:
    """Zwraca uproszczony kontekst magazynu (lista produktów i ilości)"""
    result = await db.execute(select(Product.name, Product.quantity))
    products = result.all()
    context = "\n".join([f"{p[0]}: {p[1]} sztuk" for p in products])
    return f"Stan magazynowy:\n{context}" if products else "Brak danych o produktach."