"""Celery worker entry point."""

from worker_service.tasks import celery_app

if __name__ == "__main__":
    celery_app.worker_main([
        'worker',
        '--loglevel=info',
        '--concurrency=2',
        '--max-tasks-per-child=1000',
    ])
