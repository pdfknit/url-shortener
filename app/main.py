from fastapi import FastAPI
from app.core.config import settings
from app.core.logging import setup_logging
from app.db.base import init_models

init_models()
setup_logging()
app = FastAPI(title="Shorty", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok", "env": settings.ENV}
