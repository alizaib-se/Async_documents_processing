import os
import sys
from pathlib import Path

from dotenv import load_dotenv

env_path = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=env_path)


class Config:
    STORAGE_PATH = "/home/ali-zaib/codebase/personal/up_Doriel_Phase_0_task/storage"
    MAX_UPLOAD_SIZE = 104857600

    def __init__(self):
        self.database_url: str = self._get_required("DATABASE_URL")
        self.storage_path: str = self.STORAGE_PATH
        self.redis_url: str = self._get_required("REDIS_URL")
        self.api_host: str = os.getenv("API_HOST", "0.0.0.0")
        self.api_port: int = int(os.getenv("API_PORT", "8000"))
        self.max_upload_size: int = self.MAX_UPLOAD_SIZE
        self.api_token: str = self._get_required("API_TOKEN")

    def _get_required(self, key: str) -> str:
        value = os.getenv(key)
        if not value:
            print(f"ERROR: Required environment variable '{key}' is not set", file=sys.stderr)
            print("Please configure all required variables in api_service/.env", file=sys.stderr)
            sys.exit(1)
        return value


config = Config()
