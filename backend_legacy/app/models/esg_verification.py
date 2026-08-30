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



class ESGVerification(Base):

    __tablename__ = "esg_verification"


    id = Column(

        Integer,

        primary_key=True,

        index=True

    )


    document_id = Column(

        Integer,

        ForeignKey("documents.id"),

        nullable=False

    )


    variable_id = Column(

        Integer,

        ForeignKey("esg_variables.id"),

        nullable=False

    )


    ai_status = Column(

        String(50),

        nullable=False

    )


    analyst_status = Column(

        String(50),

        default="Pending",

        nullable=False

    )


    analyst_comment = Column(

        Text,

        nullable=True

    )


    verified_by = Column(

        Integer,

        ForeignKey("users.id"),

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