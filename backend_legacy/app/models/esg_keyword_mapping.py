from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    ForeignKey,
)

from app.database.session import Base



class ESGKeywordMapping(Base):

    __tablename__ = "esg_keyword_mapping"


    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )


    variable_id = Column(
        Integer,
        ForeignKey("esg_variables.id"),
        nullable=False,
    )


    keyword = Column(
        String(255),
        nullable=False,
    )


    keyword_type = Column(
        String(50),
        nullable=False,
    )


    importance = Column(
        Float,
        default=1.0,
    )


    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )