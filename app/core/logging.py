import sys
from loguru import logger
from app.core.config import settings


def setup_logging():
    logger.remove()
    level = "DEBUG" if settings.DEBUG else "INFO"
    logger.add(
        sys.stdout,
        level=level,
        backtrace=False,
        diagnose=False,
        enqueue=True,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
               "<level>{level: <8}</level> | {message}"
    )
