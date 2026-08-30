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



class IntegratedRecommendation(Base):

    __tablename__ = "integrated_recommendations"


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


    category = Column(

        String(100),

        nullable=False

    )


    priority = Column(

        String(50),

        nullable=False

    )


    recommendation = Column(

        Text,

        nullable=False

    )


    created_at = Column(

        DateTime,

        default=datetime.utcnow

    )