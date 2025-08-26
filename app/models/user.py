from __future__ import annotations

import enum
from typing import List

from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime


class Role(str, enum.Enum):
    user = "user"
    admin = "admin"


class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True)
    hashed_password: str
    role: Role = Field(default=Role.user)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    links: List["Link"] = Relationship(back_populates="owner")
