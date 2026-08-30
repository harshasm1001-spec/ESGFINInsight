from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Float,
    DateTime,
    ForeignKey,
)

from app.database.session import Base



class ESGAssessment(Base):

    __tablename__ = "esg_assessments"


    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )


    company_id = Column(
        Integer,
        ForeignKey("companies.id"),
        nullable=False,
    )


    document_id = Column(
        Integer,
        ForeignKey("documents.id"),
        nullable=False,
    )


    variable_id = Column(
        Integer,
        ForeignKey("esg_variables.id"),
        nullable=False,
    )


    quantitative_score = Column(
        Integer,
        default=0,
    )


    qualitative_score = Column(
        Integer,
        default=0,
    )


    final_score = Column(
        Integer,
        default=0,
    )


    confidence_score = Column(
        Float,
        nullable=True,
    )


    status = Column(
        String(20),
        default="PENDING",
    )


    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )