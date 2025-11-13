from pydantic import BaseModel, Field


class CategoryCreateDTO(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)

    class Config:
        from_attributes = True


class CategoryUpdateDTO(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)

    class Config:
        from_attributes = True


class CategoryReadDTO(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


class CategorySimpleDTO(BaseModel):  # używane w ProductReadDTO
    id: int
    name: str

    class Config:
        from_attributes = True
