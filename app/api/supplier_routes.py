from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.util import await_only

from app.db.session import get_db
from app.security.auth_dependencies import get_current_user
from app.models_tables.user import User
from app.schemas.supplier_dto import SupplierCreateDTO, SupplierReadDTO, SupplierUpdateDTO
from app.services import supplier_service


router = APIRouter(
    prefix="/suppliers",
    tags=["suppliers"]
)

#CREATE
@router.post("/create", response_model=SupplierReadDTO, status_code=status.HTTP_201_CREATED)
async def create_supplier(
        supplier_data: SupplierCreateDTO,
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
        return await supplier_service.create_supplier(supplier_data, db)
#-------------------------------------------------------------------


#READ ALL
@router.get("/read_all", response_model=list[SupplierReadDTO])
async def read_all_suppliers(
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
        return await supplier_service.get_all_suppliers(db)
#-------------------------------------------------------------------


# READ BY ID
@router.get("/read/{id}", response_model=SupplierReadDTO)
async def read_supplier_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await supplier_service.get_supplier_by_id(id, db)
#-------------------------------------------------------------------


# UPDATE
@router.put("/update/{id}", response_model=SupplierReadDTO)
async def update_supplier_by_id(
    id: int,
    update_data: SupplierUpdateDTO,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await supplier_service.update_supplier(id, update_data, db)
#-------------------------------------------------------------------


# DELETE
@router.delete("/delete/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_supplier_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    await supplier_service.delete_supplier(id, db)