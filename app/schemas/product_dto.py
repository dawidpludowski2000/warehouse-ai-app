from pydantic import BaseModel, Field
from app.schemas.category_dto import CategorySimpleDTO
from app.schemas.location_dto import LocationSimpleDTO


class ProductCreateDTO(BaseModel):
    name: str = Field(..., min_length=1)
    quantity: int = Field(0, ge=0)
    price: float = Field(..., ge=0)
    category_id: int
    location_id: int

    class Config:
        from_attributes = True


class ProductUpdateDTO(BaseModel):
    quantity: int = Field(..., ge=0)

    class Config:
        from_attributes = True


class ProductReadDTO(BaseModel):
    id: int
    name: str
    quantity: int
    price: float
    category: CategorySimpleDTO
    location: LocationSimpleDTO

    class Config:
        from_attributes = True
