"""Local file storage utilities."""

import os
import shutil
from pathlib import Path
from typing import BinaryIO
from uuid import UUID


class StorageManager:
    """Manages local file storage with tenant isolation."""

    def __init__(self, base_path: str):
        """
        Initialize storage manager.

        Args:
            base_path: Base directory for file storage
        """
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)

    def generate_storage_key(self, tenant_id: str, document_id: str, filename: str) -> str:
        """
        Generate storage key for a file.

        Args:
            tenant_id: Tenant identifier
            document_id: Document UUID as string
            filename: Original filename

        Returns:
            Storage key in format: tenant_id/document_id/filename
        """
        return f"{tenant_id}/{document_id}/{filename}"

    def store_file(self, storage_key: str, file_obj: BinaryIO) -> str:
        """
        Store a file to local storage.

        Args:
            storage_key: Storage key for the file
            file_obj: File object to store

        Returns:
            Storage key of the stored file
        """
        file_path = self.base_path / storage_key
        file_path.parent.mkdir(parents=True, exist_ok=True)

        with open(file_path, "wb") as f:
            shutil.copyfileobj(file_obj, f)

        return storage_key

    def get_file_path(self, storage_key: str) -> Path:
        """
        Get full path for a storage key.

        Args:
            storage_key: Storage key

        Returns:
            Full file path
        """
        return self.base_path / storage_key

    def file_exists(self, storage_key: str) -> bool:
        """
        Check if file exists.

        Args:
            storage_key: Storage key

        Returns:
            True if file exists
        """
        return self.get_file_path(storage_key).exists()

    def delete_file(self, storage_key: str):
        """
        Delete a file from storage.

        Args:
            storage_key: Storage key
        """
        file_path = self.get_file_path(storage_key)
        if file_path.exists():
            file_path.unlink()
