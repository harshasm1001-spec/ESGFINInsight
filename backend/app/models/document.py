from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database.session import Base
from app.models.base import TimestampMixin, TenantMixin

class Document(Base, TimestampMixin, TenantMixin):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    financial_year = Column(String(20), nullable=False)
    document_type = Column(String(50), nullable=False) # BRSR_PDF, FINANCIAL_EXCEL, OTHER
    
    original_filename = Column(String(255), nullable=False)
    stored_filename = Column(String(255), nullable=False, unique=True)
    file_size = Column(Integer, nullable=False)
    mime_type = Column(String(100), nullable=False)
    file_hash = Column(String(64), nullable=False, index=True) # SHA-256 for duplicate prevention
    
    uploaded_by_id = Column(Integer, ForeignKey('users.id', ondelete='SET NULL'), nullable=True)
    
    # Statuses
    processing_status = Column(String(30), default="QUEUED") # QUEUED, PROCESSING, COMPLETED, FAILED
    error_message = Column(String(1000), nullable=True)
    
    # Relationships
    company = relationship("Company", back_populates="documents")
    uploaded_by = relationship("User")
    
    def __repr__(self) -> str:
        return f"<Document(type='{self.document_type}', filename='{self.original_filename}')>"
