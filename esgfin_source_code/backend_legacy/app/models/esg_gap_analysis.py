from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
    DateTime,
    Integer,
    String,
    Text,
    ForeignKey,
)

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.database.session import Base


class ESGGapAnalysis(Base):

    __tablename__ = "esg_gap_analysis"


    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )


    document_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("documents.id"),
        nullable=False,
    )


    variable_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("esg_variables.id"),
        nullable=False,
    )


    status: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )


    gap_description: Mapped[str] = mapped_column(
        Text,
        nullable=True,
    )


    recommendation: Mapped[str] = mapped_column(
        Text,
        nullable=True,
    )


    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )