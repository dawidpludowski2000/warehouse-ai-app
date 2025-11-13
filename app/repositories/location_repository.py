from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models_tables.location import Location
from app.schemas.location_dto import LocationCreateDTO

async def create_location(data: LocationCreateDTO, db: AsyncSession) -> Location:
    new_location = Location(
        name = data.name,
        description = data.description,
    )

    db.add(new_location)

    await db.commit()
    await db.refresh(new_location)

    return new_location
#-------------------------------------------------------------------


async def get_all_location(db: AsyncSession) -> list[Location]:
    result = await db.execute(select(Location))
    return result.scalars().all()