from fastapi import FastAPI
from app.core.config import settings
from app.core.logging import setup_logging
from app.db.base import init_models
from app.api.v1 import auth, links
from app.api.v1.links import redirect_router

setup_logging()

app = FastAPI(
    title=settings.APP_NAME,
    version="0.3.1",
    docs_url="/docs",
    redoc_url="/redoc",
)

# создаём таблицы при старте
init_models()


@app.get("/health")
def health():
    return {"status": "ok", "env": settings.ENV}


# API
app.include_router(auth.router, prefix="/v1/auth", tags=["auth"])
app.include_router(links.router, prefix="/v1/links", tags=["links"])
app.include_router(redirect_router)
