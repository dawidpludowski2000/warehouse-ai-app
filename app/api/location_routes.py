from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from sqlalchemy.util import await_only

from app.db.session import get_db
from app.models_tables.user import User
from app.models_tables.location import Location
from app.schemas.location_dto import LocationCreateDTO, LocationReadDTO
from app.services.location_service import create_location, get_all_locations
from app.security.auth_dependencies import get_current_user


router = APIRouter(
    prefix="/location",
    tags=["locations"]
)


# CREATE
@router.post("/create", response_model=LocationReadDTO, status_code=status.HTTP_201_CREATED)
async def create_new_location(
        location_data: LocationCreateDTO,
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user)
):

        return await create_location(location_data, db)
#-------------------------------------------------------------------


# READ ALL
@router.get("/read_all", response_model=list[LocationReadDTO])
async def read_all_locations(
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user)
):

        return await get_all_locations(db)