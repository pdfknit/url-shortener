from __future__ import annotations

from sqlmodel import SQLModel, Field
from datetime import datetime, date


class ClickEvent(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    link_id: int = Field(index=True)
    ts: datetime = Field(default_factory=datetime.utcnow)
    ip: str | None = None
    user_agent: str | None = None
    referrer: str | None = None


class LinkStatDaily(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    link_id: int = Field(index=True)
    stat_date: date = Field(index=True)
    clicks: int = 0
    unique_ips: int = 0
