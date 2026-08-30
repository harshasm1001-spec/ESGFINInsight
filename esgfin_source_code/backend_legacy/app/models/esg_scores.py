from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
    DateTime,
    Float,
    ForeignKey,
    Integer,
)

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.database.session import Base



class ESGScore(Base):

    __tablename__ = "esg_scores"


    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )


    document_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("documents.id"),
        nullable=False
    )


    qualitative_esg_score: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0
    )


    quantitative_esg_score: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0
    )


    environmental_score: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0
    )


    social_score: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0
    )


    governance_score: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0
    )


    final_esg_score: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0
    )


    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        default=datetime.utcnow
    )


    def __repr__(self):

        return (
            f"<ESGScore "
            f"document_id={self.document_id}, "
            f"score={self.final_esg_score}>"
        )