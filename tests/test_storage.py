"""Tests for storage manager."""

import io
from uuid import uuid4

from shared.storage import StorageManager


def test_generate_storage_key(storage_manager):
    """Test storage key generation."""
    tenant_id = "tenant_123"
    document_id = uuid4()
    filename = "document.pdf"

    storage_key = storage_manager.generate_storage_key(tenant_id, document_id, filename)

    assert storage_key == f"{tenant_id}/{document_id}/{filename}"


def test_store_and_retrieve_file(storage_manager, test_file):
    """Test storing and retrieving a file."""
    filename, content = test_file
    storage_key = f"test_tenant/{uuid4()}/{filename}"

    # Store file
    file_obj = io.BytesIO(content)
    result_key = storage_manager.store_file(storage_key, file_obj)

    assert result_key == storage_key
    assert storage_manager.file_exists(storage_key)

    # Retrieve file
    file_path = storage_manager.get_file_path(storage_key)
    assert file_path.exists()

    with open(file_path, "rb") as f:
        stored_content = f.read()

    assert stored_content == content


def test_file_exists(storage_manager):
    """Test file existence check."""
    storage_key = "tenant/doc/file.txt"

    assert not storage_manager.file_exists(storage_key)

    # Create file
    file_obj = io.BytesIO(b"content")
    storage_manager.store_file(storage_key, file_obj)

    assert storage_manager.file_exists(storage_key)


def test_delete_file(storage_manager, test_file):
    """Test file deletion."""
    filename, content = test_file
    storage_key = f"test_tenant/{uuid4()}/{filename}"

    # Store file
    file_obj = io.BytesIO(content)
    storage_manager.store_file(storage_key, file_obj)

    assert storage_manager.file_exists(storage_key)

    # Delete file
    storage_manager.delete_file(storage_key)

    assert not storage_manager.file_exists(storage_key)
