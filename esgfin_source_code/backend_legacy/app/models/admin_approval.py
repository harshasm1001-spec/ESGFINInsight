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



class AdminApproval(Base):

    __tablename__ = "admin_approvals"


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


    review_id = Column(
        Integer,
        ForeignKey("analyst_reviews.id"),
        nullable=False
    )


    status = Column(
        String(50),
        default="Pending"
    )


    admin_comment = Column(
        Text,
        nullable=True
    )


    approved_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True
    )


    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )


    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )