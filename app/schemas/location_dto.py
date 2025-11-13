from pydantic import BaseModel, Field


class LocationCreateDTO(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    description: str | None = None

    class Config:
        from_attributes = True


class LocationUpdateDTO(BaseModel):
    name: str | None = Field(None, max_length=50)
    description: str | None = None

    class Config:
        from_attributes = True


class LocationReadDTO(BaseModel):
    id: int
    name: str
    description: str | None = None

    class Config:
        from_attributes = True


class LocationSimpleDTO(BaseModel):  # używane w ProductReadDTO
    id: int
    name: str

    class Config:
        from_attributes = True
