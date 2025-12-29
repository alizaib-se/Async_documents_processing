"""Tests for database models."""

from uuid import uuid4

from shared.models import Document, DocumentStatus


def test_create_document(db_session):
    """Test creating a document record."""
    document = Document(
        id=uuid4(),
        tenant_id="tenant_123",
        original_filename="test.pdf",
        storage_key="tenant_123/doc_id/test.pdf",
        status=DocumentStatus.UPLOADED
    )

    db_session.add(document)
    db_session.commit()

    # Retrieve document
    retrieved = db_session.query(Document).filter(Document.id == document.id).first()

    assert retrieved is not None
    assert retrieved.tenant_id == "tenant_123"
    assert retrieved.original_filename == "test.pdf"
    assert retrieved.status == DocumentStatus.UPLOADED


def test_document_status_update(db_session):
    """Test updating document status."""
    document = Document(
        id=uuid4(),
        tenant_id="tenant_456",
        original_filename="doc.txt",
        storage_key="tenant_456/id/doc.txt",
        status=DocumentStatus.UPLOADED
    )

    db_session.add(document)
    db_session.commit()

    # Update status
    document.status = DocumentStatus.PROCESSED
    db_session.commit()

    # Verify update
    retrieved = db_session.query(Document).filter(Document.id == document.id).first()
    assert retrieved.status == DocumentStatus.PROCESSED


def test_tenant_filtering(db_session):
    """Test filtering documents by tenant."""
    tenant1_doc = Document(
        id=uuid4(),
        tenant_id="tenant_1",
        original_filename="doc1.pdf",
        storage_key="tenant_1/id/doc1.pdf",
        status=DocumentStatus.UPLOADED
    )

    tenant2_doc = Document(
        id=uuid4(),
        tenant_id="tenant_2",
        original_filename="doc2.pdf",
        storage_key="tenant_2/id/doc2.pdf",
        status=DocumentStatus.UPLOADED
    )

    db_session.add(tenant1_doc)
    db_session.add(tenant2_doc)
    db_session.commit()

    # Filter by tenant
    tenant1_docs = db_session.query(Document).filter(Document.tenant_id == "tenant_1").all()

    assert len(tenant1_docs) == 1
    assert tenant1_docs[0].tenant_id == "tenant_1"
