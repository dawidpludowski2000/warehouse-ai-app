from sqlalchemy.ext.asyncio import AsyncSession
from app.models_tables.stock import Stock
from app.schemas.stock_dto import StockCreateDTO, StockReadDTO, StockUpdateDTO
from app.repositories import stock_repository


# CREATE
async def create_stock(stock_data: StockCreateDTO, db: AsyncSession) -> StockReadDTO:
    stock = await stock_repository.create_stock(stock_data, db)
    return StockReadDTO(
        id = stock.id,
        product_name = stock.product.name,
        location = stock.location,
        quantity = stock.quantity
    )


# GET_ALL
async def get_all_stocks(db: AsyncSession) -> list[StockReadDTO]:
    stocks = await stock_repository.get_all_stocks(db)
    return [
        StockReadDTO(
            id = s.id,
            product_name = s.product.name,
            location = s.location,
            quantity = s.quantity
        )
        for s in stocks
    ]


# GET BY ID
async def get_stock_by_id(stock_id: int, db: AsyncSession) -> StockReadDTO | None:
    stock = await stock_repository.get_stock_by_id(stock_id, db)
    if not stock:
        return None

    return StockReadDTO(
        id = stock.id,
        product_name = stock.product.name,
        location = stock.location,
        quantity = stock.quantity
    )


# UPDATE
async def update_stock(stock_id: int, update_data: StockUpdateDTO, db: AsyncSession) -> StockReadDTO | None:
    stock = await stock_repository.get_stock_by_id(stock_id, db)
    if not stock:
        return None

    updated_stock = stock_repository.update_stock(stock, update_data, db)
    return StockReadDTO(
        id = updated_stock.id,
        product_name = updated_stock.product.name,
        location = updated_stock.location,
        quantity = updated_stock.quantity
    )


# DELETE
async def delete_stock(stock_id: int, db: AsyncSession) -> bool:
    stock = await stock_repository.get_stock_by_id(stock_id, db)
    if not stock:
        return False
    await stock_repository.delete_stock(stock, db)
    return True