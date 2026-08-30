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



class FinancialVerification(Base):

    __tablename__ = "financial_verification"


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


    recommendation_id = Column(

        Integer,

        ForeignKey("financial_recommendations.id"),

        nullable=False

    )


    ai_status = Column(

        String(50),

        nullable=False,

        default="Generated"

    )


    analyst_status = Column(

        String(50),

        nullable=False,

        default="Pending"

    )


    analyst_comment = Column(

        Text,

        nullable=True

    )


    verified_by = Column(

        Integer,

        nullable=True

    )


    verified_at = Column(

        DateTime,

        nullable=True

    )


    created_at = Column(

        DateTime,

        default=datetime.utcnow

    )