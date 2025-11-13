# Inicjalizacja połączenia z bazą danych (engine) oraz lokalnej sesji (SessionLocal)
# Zawiera funkcję get_db() używaną jako dependency injection w FastAPI

from sqlalchemy     import create_engine
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from app.config import settings

# Tworzy silnik bazy danych na podstawie URL z konfiguracji
async_engine = create_async_engine(settings.DATABASE_URL, echo=True)

# Klasa sesji do komunikacji z bazą danych
SessionLocal = async_sessionmaker(bind=async_engine, expire_on_commit=False)


async def get_db() -> AsyncSession:
    async with SessionLocal() as session:
        yield session
