from fastapi import HTTPException


def validate_tenant_id(tenant_id: str) -> str:
    if not tenant_id or not tenant_id.strip():
        raise HTTPException(status_code=400, detail="tenant_id is required")
    if len(tenant_id) > 255:
        raise HTTPException(status_code=400, detail="tenant_id too long (max 255 characters)")
    return tenant_id.strip()


def validate_filename(filename: str) -> str:
    if not filename:
        return "unnamed_file"
    if len(filename) > 512:
        raise HTTPException(status_code=400, detail="filename too long (max 512 characters)")
    return filename
