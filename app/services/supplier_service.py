from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from app.schemas.supplier_dto import SupplierCreateDTO, SupplierReadDTO, SupplierUpdateDTO
from app.repositories import supplier_repository

# CREATE
async def create_supplier(supplier_data: SupplierCreateDTO, db: AsyncSession) -> SupplierReadDTO:
    supplier = await supplier_repository.create_supplier(supplier_data, db)
    return SupplierReadDTO.model_validate(supplier)


# READ ALL
async def get_all_suppliers(db: AsyncSession) -> list[SupplierReadDTO]:
    suppliers = await supplier_repository.get_all_suppliers(db)
    return [SupplierReadDTO.model_validate(s) for s in suppliers]


# READ BY ID
async def get_supplier_by_id(supplier_id: int, db: AsyncSession) -> SupplierReadDTO:
    supplier = await supplier_repository.get_supplier_by_id(supplier_id, db)
    if not supplier:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Supplier not found")
    return SupplierReadDTO.model_validate(supplier)


# UPDATE
async def update_supplier(supplier_id: int, update_data: SupplierUpdateDTO, db: AsyncSession) -> SupplierReadDTO:
    supplier = await supplier_repository.update_supplier(supplier_id, update_data, db)
    return SupplierReadDTO.model_validate(supplier)


# DELETE
async def delete_supplier(supplier_id: int, db: AsyncSession) -> None:
    await supplier_repository.delete_supplier(supplier_id, db)