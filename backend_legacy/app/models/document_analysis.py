from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey,
)

from app.database.session import Base



class DocumentAnalysis(Base):

    __tablename__ = "document_analysis"


    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )


    document_id = Column(
        Integer,
        ForeignKey("documents.id"),
        nullable=False,
    )


    company_id = Column(
        Integer,
        ForeignKey("companies.id"),
        nullable=False,
    )


    total_pages = Column(
        Integer,
        nullable=True,
    )


    extracted_text = Column(
        Text,
        nullable=True,
    )


    extracted_tables = Column(
        Text,
        nullable=True,
    )


    environmental_sections = Column(
        Text,
        nullable=True,
    )


    social_sections = Column(
        Text,
        nullable=True,
    )


    governance_sections = Column(
        Text,
        nullable=True,
    )


    processing_status = Column(
        String(20),
        nullable=False,
        default="PENDING",
    )


    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )


    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )