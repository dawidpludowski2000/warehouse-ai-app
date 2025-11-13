from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status
from app.models_tables.supplier import Supplier
from app.schemas.supplier_dto import SupplierCreateDTO, SupplierUpdateDTO


# CREATE
async def create_supplier(supplier_data: SupplierCreateDTO, db: AsyncSession) -> Supplier:
    new_supplier = Supplier(
        name=supplier_data.name,
        email=supplier_data.email,
        phone=supplier_data.phone,
        address=supplier_data.address,
        is_active=True
    )
    db.add(new_supplier)

    await db.commit()
    await db.refresh(new_supplier)
    return new_supplier
#-------------------------------------------------------------------


# READ ALL
async def get_all_suppliers(db: AsyncSession) -> list[Supplier]:
    stmt = select(Supplier)
    result = await db.execute(stmt)
    return result.scalars().all()
#-------------------------------------------------------------------


# READ BY ID
async def get_supplier_by_id(supplier_id: int, db: AsyncSession) -> Supplier | None:
    stmt = select(Supplier).where(Supplier.id == supplier_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()
#-------------------------------------------------------------------


# UPDATE
async def update_supplier(supplier_id: int, update_data: SupplierUpdateDTO, db: AsyncSession) -> Supplier:
    stmt = select(Supplier).where(Supplier.id == supplier_id)
    result = await db.execute(stmt)
    supplier = result.scalar_one_or_none()

    if not supplier:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Supplier not found")

    supplier.name = update_data.name or supplier.name
    supplier.email = update_data.email or supplier.email
    supplier.phone = update_data.phone or supplier.phone
    supplier.address = update_data.address or supplier.address
    if update_data.is_active is not None:
        supplier.is_active = update_data.is_active

    await db.commit()
    await db.refresh(supplier)
    return supplier
#-------------------------------------------------------------------


# DELETE
async def delete_supplier(supplier_id: int, db: AsyncSession) -> None:
    stmt = select(Supplier).where(Supplier.id == supplier_id)
    result = await db.execute(stmt)
    supplier = result.scalar_one_or_none()

    if not supplier:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Supplier not found")

    await db.delete(supplier)
    await db.commit()
