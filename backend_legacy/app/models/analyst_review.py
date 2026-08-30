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



class AnalystReview(Base):

    __tablename__ = "analyst_reviews"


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


    analyst_id = Column(

        Integer,

        ForeignKey("users.id"),

        nullable=False

    )


    assessment_type = Column(

        String(50),

        nullable=False

    )


    status = Column(

        String(50),

        nullable=False,

        default="Pending"

    )


    analyst_comments = Column(

        Text,

        nullable=True

    )


    submitted_at = Column(

        DateTime,

        nullable=True

    )


    created_at = Column(

        DateTime,

        default=datetime.utcnow

    )