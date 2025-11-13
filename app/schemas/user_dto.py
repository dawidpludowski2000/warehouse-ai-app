from pydantic import BaseModel, Field, EmailStr
from datetime import datetime

class UserCreateDTO(BaseModel):
    email: EmailStr = Field(..., min_length=1)
    password: str

class UserReadDTO(BaseModel):
    id: int
    email: EmailStr
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

class UserLoginDTO(BaseModel):
    email: EmailStr
    password: str



