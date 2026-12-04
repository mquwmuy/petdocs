from celery import Celery
from app.core.config import settings


celery_app = Celery(
    "petdocs",
    broker=settings.CELERY_BROKER,
    backend=settings.CELERY_BROKER,
    include=["app.tasks"]
)