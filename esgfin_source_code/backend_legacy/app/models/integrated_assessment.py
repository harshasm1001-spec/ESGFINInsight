from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    DateTime,
    ForeignKey
)

from app.database.session import Base



class IntegratedAssessment(Base):

    __tablename__ = "integrated_assessments"



    id = Column(

        Integer,

        primary_key=True,

        index=True

    )



    company_id = Column(

        Integer,

        ForeignKey("companies.id"),

        nullable=False

    )



    document_id = Column(

        Integer,

        ForeignKey("documents.id"),

        nullable=False

    )



    # ESG Score

    esg_score = Column(

        Float,

        nullable=False

    )



    # Financial Compliance Score

    financial_score = Column(

        Float,

        nullable=False

    )



    # Final Integrated Score

    integrated_score = Column(

        Float,

        nullable=False

    )



    # Performance Category

    performance_category = Column(

        String(50),

        nullable=False

    )



    created_at = Column(

        DateTime,

        default=datetime.utcnow

    )