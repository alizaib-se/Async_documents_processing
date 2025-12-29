import logging
import time
from uuid import UUID

from worker_service.celery_app import celery_app
from worker_service.config import config
from shared.database import DatabaseManager
from shared.models import Document, DocumentStatus

logger = logging.getLogger(__name__)
db_manager = DatabaseManager(config.database_url)


@celery_app.task(bind=True, max_retries=3, default_retry_delay=60)
def process_document(self, document_id: str, tenant_id: str):
    logger.info(f"Processing document: document_id={document_id}, tenant_id={tenant_id}")

    try:
        doc_uuid = UUID(document_id)

        with db_manager.get_session() as session:
            document = session.query(Document).filter(Document.id == doc_uuid).first()
            if not document:
                logger.error(f"Document not found: document_id={document_id}, tenant_id={tenant_id}")
                return

            if document.tenant_id != tenant_id:
                logger.error(f"Tenant mismatch: expected={tenant_id}, actual={document.tenant_id}")
                return

            original_filename = document.original_filename
            document.status = DocumentStatus.PROCESSING
            session.commit()

        logger.info(f"Processing file: {original_filename} for tenant_id={tenant_id}")
        time.sleep(2)

        with db_manager.get_session() as session:
            document = session.query(Document).filter(Document.id == doc_uuid).first()
            document.status = DocumentStatus.PROCESSED
            session.commit()

        logger.info(f"Document processed successfully: document_id={document_id}, tenant_id={tenant_id}")

    except Exception as e:
        logger.error(f"Processing failed for document_id={document_id}, tenant_id={tenant_id}: {str(e)}")

        try:
            with db_manager.get_session() as session:
                document = session.query(Document).filter(Document.id == UUID(document_id)).first()
                if document:
                    document.status = DocumentStatus.FAILED
                    session.commit()
        except Exception as update_error:
            logger.error(f"Failed to update status to FAILED: {str(update_error)}")

        try:
            raise self.retry(exc=e)
        except self.MaxRetriesExceededError:
            logger.error(f"Max retries exceeded for document_id={document_id}")
            raise
