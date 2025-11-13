import os
from openai import OpenAI
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.ai.chat_repository import get_product_context
from app.services.ai.query_logger_service import log_user_query  # ✅ import nowej logiki

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

async def generate_ai_response(user_message: str, db: AsyncSession) -> str:
    #  Zaloguj zapytanie użytkownika
    await log_user_query(user_message, db)

    #  Pobierz kontekst z magazynu
    context = await get_product_context(db)

    #  Stwórz prompt
    prompt = f"""
    Jesteś asystentem magazynu. Odpowiadasz na pytania o stany magazynowe produktów.
    KONTEKST:
    {context}
    PYTANIE:
    {user_message}
    """

    #  Wywołanie OpenAI
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Jesteś pomocnym asystentem magazynowym."},
            {"role": "user", "content": prompt},
        ],
    )

    return response.choices[0].message.content
