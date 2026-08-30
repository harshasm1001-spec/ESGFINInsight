from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Boolean,
    DateTime,
)

from app.database.session import Base


class ESGVariable(Base):

    __tablename__ = "esg_variables"


    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )


    code = Column(
        String(10),
        unique=True,
        nullable=False,
    )


    pillar = Column(
        String(50),
        nullable=False,
    )


    variable_name = Column(
        String(255),
        nullable=False,
    )


    description = Column(
        Text,
        nullable=True,
    )


    is_active = Column(
        Boolean,
        default=True,
    )


    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )