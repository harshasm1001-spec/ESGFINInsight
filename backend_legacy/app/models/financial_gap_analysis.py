from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    Text,
    DateTime,
    ForeignKey
)

from app.database.session import Base



class FinancialGapAnalysis(Base):

    __tablename__ = "financial_gap_analysis"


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


    ratio_name = Column(

        String(100),

        nullable=False

    )


    ratio_value = Column(

        Float,

        nullable=True

    )


    score = Column(

        Float,

        nullable=True

    )


    status = Column(

        String(50),

        nullable=False

    )


    gap_description = Column(

        Text,

        nullable=True

    )


    recommendation = Column(

        Text,

        nullable=True

    )


    created_at = Column(

        DateTime,

        default=datetime.utcnow

    )