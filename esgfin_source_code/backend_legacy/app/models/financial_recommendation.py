from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey
)

from app.database.session import Base



class FinancialRecommendation(Base):

    __tablename__ = "financial_recommendations"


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


    gap_id = Column(

        Integer,

        ForeignKey("financial_gap_analysis.id"),

        nullable=False

    )


    recommendation_type = Column(

        String(100),

        nullable=False

    )


    recommendation_text = Column(

        Text,

        nullable=False

    )


    priority = Column(

        String(50),

        nullable=False

    )


    created_at = Column(

        DateTime,

        default=datetime.utcnow

    )