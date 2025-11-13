from app.schemas.location_dto import LocationCreateDTO, LocationReadDTO
from app.repositories import location_repository
from app.repositories.location_repository import get_all_location
from sqlalchemy.ext.asyncio import AsyncSession
from app.models_tables.location import Location


# CREATE
async def create_location(data: LocationCreateDTO, db: AsyncSession) -> Location:
    location = await location_repository.create_location(data, db)

    return location


# READ ALL
async def get_all_locations(db: AsyncSession) -> list[Location]:
    return await location_repository.get_all_location(db)