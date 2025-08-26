from fastapi import FastAPI

from app.api.v1.links import redirect_router
from app.core.config import settings
from app.core.logging import setup_logging
from app.db.base import init_models
from app.api.v1 import auth, links

init_models()

app = FastAPI(
    title=settings.APP_NAME,
    version="0.2.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

setup_logging()


@app.get("/health")
def health():
    return {"status": "ok", "env": settings.ENV}


app.include_router(auth.router, prefix="/v1/auth", tags=["auth"])
app.include_router(links.router, prefix="/v1/links", tags=["links"])
app.include_router(redirect_router)