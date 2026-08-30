import os
from celery import Celery
from dotenv import load_dotenv

load_dotenv()

# Use the provided URL for both broker and backend (PostgreSQL supports both via SQLAlchemy)
CELERY_BROKER_URL = os.getenv("REDIS_URL", "sqla+sqlite:///./celery.db")
# For the backend, Celery expects db+ instead of sqla+ for SQLAlchemy URLs
CELERY_RESULT_BACKEND = os.getenv("CELERY_RESULT_BACKEND", "db+sqlite:///./celery_results.db")

celery_app = Celery(
    "esgfin_tasks",
    broker=CELERY_BROKER_URL,
    backend=CELERY_RESULT_BACKEND
)

celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
    worker_concurrency=2, # Keep low for local SQLite
)

@celery_app.task
def dummy_task():
    return "Celery is working!"
