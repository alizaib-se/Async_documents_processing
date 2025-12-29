import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api_service.config import config
from shared.database import DatabaseManager
from shared.storage import StorageManager

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

db_manager = DatabaseManager(config.database_url)
storage_manager = StorageManager(config.storage_path)

app = FastAPI(
    title="Document Ingestion API",
    description="Multi-tenant document upload and processing API",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from api_service.routes import router
app.include_router(router, prefix="/api/v1")


@app.on_event("startup")
async def startup_event():
    logger.info("Starting API service...")
    logger.info("Creating database tables...")
    db_manager.create_tables()
    logger.info("API service ready")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=config.api_host,
        port=config.api_port,
        reload=True
    )
