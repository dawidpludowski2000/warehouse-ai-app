from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.util import await_only

from app.db.session import get_db
from app.schemas.stock_dto import StockCreateDTO, StockReadDTO, StockUpdateDTO
from app.services import stock_service

router = APIRouter(prefix="/stocks", tags=["Stocks"])

@router.post("/create", response_model=StockReadDTO, status_code=status.HTTP_201_CREATED)
async def create_stock(
        stock_data: StockCreateDTO,
        db: AsyncSession = Depends(get_db)
):

        return await stock_service.create_stock(stock_data, db)
#-------------------------------------------------------------------


@router.get("/read_all", response_model=list[StockReadDTO])
async def read_all_stocks(
        db: AsyncSession = Depends(get_db)
):
        return await stock_service.get_all_stocks(db)
#-------------------------------------------------------------------


@router.get("/read/{id}", response_model=StockReadDTO)
async def read_stock_by_id(
        id: int,
        db: AsyncSession = Depends(get_db)
):

        stock = await stock_service.get_stock_by_id(id, db)

        if not stock:
            raise HTTPException(status_code=404, detail="Stock not found")
        return stock
#-------------------------------------------------------------------


@router.put("/update/{id}", response_model=StockReadDTO)
async def update_stock(
        id: int,
        update_data: StockUpdateDTO,
        db: AsyncSession = Depends(get_db)
):

        updated = await stock_service.update_stock(id, update_data, db)

        if not updated:
            raise HTTPException(status_code=404, detail="Stock not found")
        return updated
#-------------------------------------------------------------------


@router.delete("/delete/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_stock(
        id: int,
        db: AsyncSession = Depends(get_db)
):

        success = await stock_service.delete_stock(id, db)

        if not success:
            raise HTTPException(status_code=404, detail="Stock not found")