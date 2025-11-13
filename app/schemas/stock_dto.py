from pydantic import BaseModel, Field

class StockCreateDTO(BaseModel):
    product_id: int
    location: str = Field(..., min_length=1)
    quantity: int = Field(..., ge=0)

class StockReadDTO(BaseModel):
    id: int
    product_name: str
    location: str
    quantity: int

    class Config:
        from_attributes = True

class StockUpdateDTO(BaseModel):
    location: str | None = None
    quantity: int | None = Field(None, ge=0)


