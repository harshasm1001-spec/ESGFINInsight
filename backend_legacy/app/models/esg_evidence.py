from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    Text,
    String,
    Float,
    DateTime,
    ForeignKey,
)

from app.database.session import Base



class ESGEvidence(Base):

    __tablename__ = "esg_evidence"


    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )


    assessment_id = Column(
        Integer,
        ForeignKey("esg_assessments.id"),
        nullable=False,
    )


    document_id = Column(
        Integer,
        ForeignKey("documents.id"),
        nullable=False,
    )


    page_number = Column(
        Integer,
        nullable=True,
    )


    evidence_type = Column(
        String(50),
        nullable=True,
    )


    extracted_text = Column(
        Text,
        nullable=True,
    )


    extracted_value = Column(
        Text,
        nullable=True,
    )


    confidence_score = Column(
        Float,
        nullable=True,
    )


    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )