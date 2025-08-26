from __future__ import annotations

from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime


class Link(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    owner_id: int = Field(index=True)
    short_code: str = Field(index=True)
    target_url: str
    title: Optional[str] = None
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
