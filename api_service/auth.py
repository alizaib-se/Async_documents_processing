from fastapi import HTTPException, Security
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from api_service.config import config

security = HTTPBearer()


def verify_token(credentials: HTTPAuthorizationCredentials = Security(security)) -> str:
    if credentials.credentials != config.api_token:
        raise HTTPException(status_code=401, detail="Invalid authentication token")
    return credentials.credentials
