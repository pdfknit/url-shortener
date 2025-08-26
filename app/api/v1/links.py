from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.responses import RedirectResponse
from sqlmodel import Session, select

from app.api.deps import get_db, current_user
from app.models.link import Link
from app.models.user import User
from app.schemas.link import LinkCreate, LinkRead, LinkUpdate
from app.core.shortid import gen_code
from app.services.analytics import log_click

router = APIRouter()
redirect_router = APIRouter()


def _make_unique_code(db: Session) -> str:
    while True:
        code = gen_code()
        if not db.exec(select(Link).where(Link.short_code == code)).first():
            return code


@router.post("", response_model=LinkRead, status_code=201)
def create_link(
        data: LinkCreate,
        db: Session = Depends(get_db),
        user: User = Depends(current_user),
):
    code = data.custom_code or _make_unique_code(db)
    if data.custom_code:
        taken = db.exec(select(Link).where(Link.short_code == data.custom_code)).first()
        if taken:
            raise HTTPException(status_code=400, detail="custom_code is already taken")
    link = Link(
        owner_id=user.id,
        short_code=code,
        target_url=str(data.target_url),
        title=data.title,
        expires_at=data.expires_at,
    )
    db.add(link)
    db.commit()
    db.refresh(link)
    return link


@router.get("", response_model=list[LinkRead])
def list_links(
        db: Session = Depends(get_db),
        user: User = Depends(current_user),
        limit: int = 50,
        offset: int = 0,
):
    q = select(Link).where(Link.owner_id == user.id).order_by(Link.created_at.desc())
    return db.exec(q.offset(offset).limit(limit)).all()


@router.get("/{link_id}", response_model=LinkRead)
def get_link(link_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    link = db.get(Link, link_id)
    if not link or link.owner_id != user.id:
        raise HTTPException(status_code=404, detail="Not found")
    return link


@router.patch("/{link_id}", response_model=LinkRead)
def update_link(
        link_id: int,
        data: LinkUpdate,
        db: Session = Depends(get_db),
        user: User = Depends(current_user),
):
    link = db.get(Link, link_id)
    if not link or link.owner_id != user.id:
        raise HTTPException(status_code=404, detail="Not found")
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(link, k, v)
    db.add(link)
    db.commit()
    db.refresh(link)
    return link


@router.delete("/{link_id}", status_code=204)
def delete_link(link_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    link = db.get(Link, link_id)
    if not link or link.owner_id != user.id:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(link)
    db.commit()
    return None



@redirect_router.get("/s/{short_code}", include_in_schema=False)
def redirect(short_code: str, request: Request, db: Session = Depends(get_db)):
    link = db.exec(select(Link).where(Link.short_code == short_code)).first()
    if not link or not link.is_active:
        raise HTTPException(status_code=404, detail="Not found")
    log_click(db, link.id, request)
    return RedirectResponse(link.target_url, status_code=302)
