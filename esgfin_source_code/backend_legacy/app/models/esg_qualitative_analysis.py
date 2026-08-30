from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Text,
    DateTime,
    ForeignKey,
)

from app.database.session import Base



class ESGQualitativeAnalysis(Base):

    __tablename__ = "esg_qualitative_analysis"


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


    variable_id = Column(
        Integer,
        ForeignKey("esg_variables.id"),
        nullable=True,
    )


    category = Column(
        String(100),
        nullable=True,
    )


    detected_keyword = Column(
        String(255),
        nullable=True,
    )


    evidence_text = Column(
        Text,
        nullable=True,
    )


    page_number = Column(
        Integer,
        nullable=True,
    )


    sentiment = Column(
        String(50),
        nullable=True,
    )


    confidence_score = Column(
        Float,
        default=0.0,
    )


    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )