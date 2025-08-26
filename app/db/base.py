from sqlmodel import SQLModel
from app.db.session import engine
import app.models

def init_models():
    # заглушка - вызов metadata
    SQLModel.metadata.create_all(engine)
