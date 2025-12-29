# Document Ingestion Platform

Multi-tenant document upload and processing system.

## Setup

**1. Configure environment:**
```bash
cp api_service/.env.example api_service/.env
cp worker_service/.env.example worker_service/.env
```

Edit `.env` files:
- `api_service/.env`: Set `DATABASE_URL`, `REDIS_URL`, `API_TOKEN`
- `worker_service/.env`: Set `DATABASE_URL`, `REDIS_URL`

**2. Install dependencies:**
```bash
pip install -r api_service/requirements.txt
pip install -r worker_service/requirements.txt
```

## Running the Application

### Run API
```bash
cd api_service
PYTHONPATH=.. python -m uvicorn api_service.main:app --host 0.0.0.0 --port 8000
```

### Run Worker
```bash
cd worker_service
PYTHONPATH=.. celery -A worker_service.celery_app worker --loglevel=info -Q document_ingestion
```

### Run Tests
```bash
python run_tests.py
```

## API Usage

### Upload Document
```bash
curl -X POST http://localhost:8000/api/v1/upload \
  -H "Authorization: Bearer dev_secret_token_12345" \
  -F "file=@document.pdf" \
  -F "tenant_id=tenant_123"
```

### Health Check
```bash
curl http://localhost:8000/api/v1/health
```
