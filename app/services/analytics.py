from app.models.analytics import ClickEvent
from sqlmodel import Session
from fastapi import Request

def log_click(db: Session, link_id: int, request: Request):
    ip = request.client.host if request.client else None
    ua = request.headers.get("user-agent")
    ref = request.headers.get("referer")
    ev = ClickEvent(link_id=link_id, ip=ip, user_agent=ua, referrer=ref)
    db.add(ev); db.commit()
