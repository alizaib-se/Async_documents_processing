import os
import sys
from pathlib import Path

from dotenv import load_dotenv

env_path = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=env_path)


class Config:
    def __init__(self):
        self.database_url: str = self._get_required("DATABASE_URL")
        self.redis_url: str = self._get_required("REDIS_URL")
        self.worker_name: str = os.getenv("WORKER_NAME", "document-processor")
        self.retry_attempts: int = int(os.getenv("RETRY_ATTEMPTS", "3"))

    def _get_required(self, key: str) -> str:
        value = os.getenv(key)
        if not value:
            print(f"ERROR: Required environment variable '{key}' is not set", file=sys.stderr)
            print("Please configure all required variables in worker_service/.env", file=sys.stderr)
            sys.exit(1)
        return value


config = Config()
