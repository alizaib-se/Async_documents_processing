"""Pytest configuration and fixtures."""

import os
import tempfile
from pathlib import Path

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from shared.models import Base
from shared.database import DatabaseManager
from shared.storage import StorageManager


@pytest.fixture(scope="session")
def test_db_url():
    """Test database URL."""
    # Use PostgreSQL for tests since SQLite doesn't support all PostgreSQL types (like UUID)
    return "postgresql://postgres:postgres@localhost:5433/documents"


@pytest.fixture(scope="function")
def db_manager(test_db_url):
    """Database manager fixture."""
    manager = DatabaseManager(test_db_url)
    manager.create_tables()
    yield manager


@pytest.fixture(scope="function")
def db_session(db_manager):
    """Database session fixture."""
    with db_manager.get_session() as session:
        yield session


@pytest.fixture(scope="function")
def storage_manager():
    """Storage manager fixture with temporary directory."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield StorageManager(tmpdir)


@pytest.fixture(scope="function")
def test_file():
    """Test file fixture."""
    content = b"This is a test document content"
    return ("test_document.txt", content)
