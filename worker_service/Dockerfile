FROM python:3.11-slim

WORKDIR /app

COPY worker_service/requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

COPY shared/ /app/shared/
COPY worker_service/ /app/worker_service/

ENV PYTHONPATH=/app

CMD ["celery", "-A", "worker_service.celery_app", "worker", "--loglevel=info", "--concurrency=2", "-Q", "document_ingestion"]
