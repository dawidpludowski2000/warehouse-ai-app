import os
from openai import OpenAI
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models_tables.product import Product
from app.models_tables.ai.chat_query import ChatQuery  # jeśli masz plik chat_query.py

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


async def generate_monthly_report(db: AsyncSession) -> str:
    # pobierz dane z bazy
    product_count = await db.scalar(select(func.count(Product.id)))
    low_stock = await db.execute(select(Product.name, Product.quantity).where(Product.quantity < 5))
    low_stock_list = [f"{name}: {qty} szt." for name, qty in low_stock.all()]

    # pobierz najczęściej pytane produkty (z logów zapytań)
    top_queries = await db.execute(
        select(ChatQuery.message, func.count(ChatQuery.id))
        .group_by(ChatQuery.message)
        .order_by(func.count(ChatQuery.id).desc())
        .limit(5)
    )
    queries_summary = [f"{msg} ({count} zapytań)" for msg, count in top_queries.all()]

    # przygotuj prompt
    prompt = f"""
    Jesteś asystentem magazynowym. Na podstawie poniższych danych wygeneruj raport miesięczny w języku polskim.

    Liczba produktów w bazie: {product_count}
    Produkty z niskim stanem: {', '.join(low_stock_list) if low_stock_list else 'Brak'}
    Najczęściej pytano o: {', '.join(queries_summary) if queries_summary else 'Brak danych o zapytaniach'}

    Raport ma zawierać:
    - krótkie podsumowanie stanu magazynu
    - najważniejsze wnioski
    - rekomendacje (np. co zamówić, na co uważać)
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Jesteś asystentem magazynu generującym raporty."},
            {"role": "user", "content": prompt},
        ],
    )

    return response.choices[0].message.content.strip()
