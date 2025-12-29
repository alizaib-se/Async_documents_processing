import logging
import traceback
from uuid import uuid4

from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Depends
from sqlalchemy.exc import IntegrityError
from worker_service.tasks import process_document

from api_service.auth import verify_token
from api_service.routes.schemas import UploadResponse
from api_service.routes.validators import validate_tenant_id, validate_filename
from shared.models import Document

router = APIRouter()
logger = logging.getLogger(__name__)


def get_managers():
    from api_service.main import db_manager, storage_manager
    return db_manager, storage_manager


@router.post("/upload", response_model=UploadResponse)
async def upload_document(
    file: UploadFile = File(...),
    tenant_id: str = Form(...),
    token: str = Depends(verify_token)
):
    try:
        db_manager, storage_manager = get_managers()

        tenant_id = validate_tenant_id(tenant_id)
        filename = validate_filename(file.filename)
        document_id = uuid4()

        storage_key = storage_manager.generate_storage_key(
            tenant_id=tenant_id,
            document_id=str(document_id),
            filename=filename
        )

        logger.info(f"Storing file for tenant_id={tenant_id}, document_id={document_id}")
        storage_manager.store_file(storage_key, file.file)

        with db_manager.get_session() as session:
            document_data = Document.create(
                session=session,
                document_id=document_id,
                tenant_id=tenant_id,
                original_filename=filename,
                storage_key=storage_key
            )

        task = process_document.delay(
            document_id=str(document_id),
            tenant_id=tenant_id
        )

        logger.info(f"Document uploaded successfully: document_id={document_id}, tenant_id={tenant_id}, task_id={task.id}")

        return UploadResponse(**document_data)

    except IntegrityError as e:
        logger.warning(f"Duplicate document upload attempt: tenant_id={tenant_id}, filename={filename}")
        raise HTTPException(status_code=409, detail=f"Document '{filename}' already exists for this tenant'")
    except Exception as e:
        logger.error(f"Upload failed for tenant_id={tenant_id}: {str(e)}")
        logger.error(f"Traceback: {traceback.format_exc()}")
        raise HTTPException(status_code=500, detail="Upload failed")


@router.get("/health")
async def health_check():
    return {"status": "healthy"}
