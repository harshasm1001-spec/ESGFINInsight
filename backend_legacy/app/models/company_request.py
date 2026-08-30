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



class CompanyRequest(Base):

    __tablename__ = "company_requests"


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


    request_type = Column(

        String(100),

        nullable=False

    )


    description = Column(

        Text,

        nullable=False

    )


    status = Column(

        String(50),

        default="Pending"

    )


    created_at = Column(

        DateTime,

        default=datetime.utcnow

    )