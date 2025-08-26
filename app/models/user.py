import enum
from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field, Relationship


class Role(str, enum.Enum):
    user = "user"
    admin = "admin"


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True)
    hashed_password: str
    role: Role = Field(default=Role.user)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # 👇 корректная аннотация для SQLModel
    links: list["Link"] = Relationship(back_populates="owner")
