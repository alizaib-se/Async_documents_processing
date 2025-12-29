from pydantic import BaseModel, Field


class UploadResponse(BaseModel):
    id: str
    tenant_id: str
    original_filename: str
    status: str
    created_at: str
