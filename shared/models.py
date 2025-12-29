from datetime import datetime
from enum import Enum
from uuid import UUID as PythonUUID, uuid4

from sqlalchemy import Column, String, DateTime, Enum as SQLEnum, Index, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import declarative_base, Session

Base = declarative_base()


class DocumentStatus(str, Enum):
    UPLOADED = "uploaded"
    PROCESSING = "processing"
    PROCESSED = "processed"
    FAILED = "failed"


class Document(Base):
    __tablename__ = "documents"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    tenant_id = Column(String(255), nullable=False, index=True)
    original_filename = Column(String(512), nullable=False)
    storage_key = Column(String(1024), nullable=False, unique=True)
    status = Column(SQLEnum(DocumentStatus), nullable=False, default=DocumentStatus.UPLOADED)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        Index('idx_tenant_status', 'tenant_id', 'status'),
        UniqueConstraint('tenant_id', 'original_filename', name='uq_tenant_filename'),
    )

    @classmethod
    def create(cls, session: Session, document_id: PythonUUID, tenant_id: str, original_filename: str, storage_key: str) -> dict:
        try:
            document = cls(
                id=document_id,
                tenant_id=tenant_id,
                original_filename=original_filename,
                storage_key=storage_key,
                status=DocumentStatus.UPLOADED
            )
            session.add(document)
            session.commit()
            session.refresh(document)

            result = {
                "id": str(document.id),
                "tenant_id": document.tenant_id,
                "original_filename": document.original_filename,
                "status": document.status.value,
                "created_at": document.created_at.isoformat()
            }
            return result
        except Exception:
            session.rollback()
            raise

    @classmethod
    def get_by_id(cls, session: Session, document_id: PythonUUID) -> 'Document':
        return session.query(cls).filter(cls.id == document_id).first()

    def update_status(self, session: Session, status: DocumentStatus):
        try:
            self.status = status
            session.commit()
        except Exception:
            session.rollback()
            raise

    def __repr__(self):
        return f"<Document(id={self.id}, tenant={self.tenant_id}, status={self.status})>"
