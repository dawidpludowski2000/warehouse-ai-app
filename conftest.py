import pytest
import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

from app.db.base import Base
from app.config import settings

pytest_plugins = ("pytest_asyncio")


@pytest.fixture(scope="function")
def event_loop():
    """Oddzielna pętla asynchroniczna dla każdego testu."""
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


TEST_DATABASE_URL = "postgresql+asyncpg://admin:admin123@localhost:5432/mydb"

engine_test = create_async_engine(TEST_DATABASE_URL, echo=False, future=True)
AsyncTestingSessionLocal = sessionmaker(
    bind=engine_test, class_=AsyncSession, expire_on_commit=False
)


@pytest.fixture(scope="function", autouse=False)
async def prepare_database():
    """Drop i create wszystkich tabel przed testem."""
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Po teście nie czyścimy, by zobaczyć dane w razie błędów
    # (można dodać ponowny drop, jeśli wolisz)
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture(scope="function")
async def async_db():
    """Nowa sesja dla każdego testu, z osobnym połączeniem."""
    async_engine = create_async_engine(TEST_DATABASE_URL, echo=False, future=True)
    async_session = sessionmaker(bind=async_engine, class_=AsyncSession, expire_on_commit=False)

    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    async with async_session() as session:
        yield session

    await async_engine.dispose()

