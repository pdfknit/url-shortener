from pydantic import BaseModel, EmailStr, Field
from enum import Enum
from datetime import datetime

class Role(str, Enum):
    user = "user"
    admin = "admin"

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128)

class UserRead(UserBase):
    id: int
    role: Role
    created_at: datetime

    class Config:
        from_attributes = True
