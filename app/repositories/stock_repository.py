from cffi.model import qualify
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models_tables.stock import Stock
from app.models_tables.product import Product
from app.schemas.stock_dto import StockCreateDTO, StockUpdateDTO


async def create_stock(stock_data: StockCreateDTO, db: AsyncSession) -> Stock:
    new_stock = Stock(
        product_id = stock_data.product_id,
        location = stock_data.location,
        quantity = stock_data.quantity
    )

    db.add(new_stock)

    await db.commit()
    await db.refresh(new_stock)
    return new_stock
#--------------------------------------------------------------------------


async def get_all_stocks(db: AsyncSession) -> list[Stock]:
    result = await db.execute(select(Stock).options(selectinload(Stock.product)))
    return result.scalars().all()
    # --------------------------------------------------------------------------


async def get_stock_by_id(stock_id: int, db: AsyncSession) -> Stock | None:
    result = await db.execute(select(Stock).where(Stock.id == stock_id).options(selectinload(Stock.product)))
    return result.scalar_one_or_none()
    # --------------------------------------------------------------------------


async def update_stock(stock: Stock, update_data: StockUpdateDTO, db: AsyncSession) ->Stock:
    if update_data.location is not None:
        stock.location = update_data.location
    if update_data.quantity is not None:
        stock.quantity = update_data.quantity

    await db.commit()
    await db.refresh(stock)
    return stock
    # --------------------------------------------------------------------------


async def delete_stock(stock: Stock, db: AsyncSession) -> None:
    await db.delete(stock)
    await db.commit()
