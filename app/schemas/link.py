from pydantic import BaseModel, HttpUrl
from datetime import datetime
from typing import Optional


class LinkBase(BaseModel):
    target_url: HttpUrl
    title: Optional[str] = None
    expires_at: Optional[datetime] = None


class LinkCreate(LinkBase):
    custom_code: Optional[str] = None


class LinkRead(LinkBase):
    id: int
    short_code: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class LinkUpdate(BaseModel):
    target_url: Optional[HttpUrl] = None
    title: Optional[str] = None
    is_active: Optional[bool] = None
    expires_at: Optional[datetime] = None
