import logging

from celery import Celery
from worker_service.config import config

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

celery_app = Celery(
    'document_processor',
    broker=config.redis_url,
    backend=config.redis_url
)

celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    task_track_started=True,
    task_time_limit=300,
    task_soft_time_limit=240,
    worker_prefetch_multiplier=1,
    task_acks_late=True,
    task_reject_on_worker_lost=True,
    task_routes={
        'worker_service.tasks.process_document': {'queue': 'document_ingestion'}
    },
)

celery_app.autodiscover_tasks(['worker_service'])
