from typing import Optional

from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.util import await_only

from app.db.session import get_db
from app.models_tables.user import User
from app.repositories.product_repository import get_all_products
from app.schemas.product_dto import ProductCreateDTO, ProductReadDTO, ProductUpdateDTO
from app.security.auth_dependencies import get_current_user
from app.services.product_service import create_product, update_product, delete_product
from app.models_tables.user import User



router = APIRouter(
    prefix="/products",
    tags=["products"]
)

# CREATE
@router.post("/create", response_model= ProductReadDTO, status_code=status.HTTP_201_CREATED)
async def create_new_product(
        product_data: ProductCreateDTO,
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user)
):

        return await create_product(product_data, db)
#-------------------------------------------------------------------


# READ ALL
@router.get("/read_all", response_model=list[ProductReadDTO])
async def read_all_products(
        name: Optional[str] = Query(None, description="Filter by product name"),
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    return await get_all_products(db, name_filter=name)
#-------------------------------------------------------------------


# UPDATE
@router.put("/update/{id}", response_model=ProductReadDTO)
async def update_existing_product(
        id: int,
        update_data: ProductUpdateDTO,
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
        return await update_product(id, update_data, db)
#-------------------------------------------------------------------


# DELETE
@router.delete("/delete/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    await delete_product(id, db)