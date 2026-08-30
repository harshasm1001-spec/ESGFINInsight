from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
    DateTime,
    Integer,
    String,
)

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.database.session import Base



class FinancialDocument(Base):

    __tablename__ = "financial_documents"



    id: Mapped[int] = mapped_column(

        Integer,

        primary_key=True,

        index=True

    )



    # Company Reference

    company_id: Mapped[int] = mapped_column(

        Integer,

        nullable=False

    )



    # Existing document reference

    document_id: Mapped[int] = mapped_column(

        Integer,

        nullable=False

    )



    file_name: Mapped[str] = mapped_column(

        String(255),

        nullable=False

    )



    file_type: Mapped[str] = mapped_column(

        String(50),

        nullable=False

    )



    # FINANCIAL_INCOME
    # FINANCIAL_BALANCE

    document_type: Mapped[str] = mapped_column(

        String(50),

        nullable=False

    )



    status: Mapped[str] = mapped_column(

        String(50),

        default="Uploaded",

        nullable=False

    )



    created_at: Mapped[datetime] = mapped_column(

        DateTime(timezone=True),

        server_default=func.now(),

        nullable=False

    )



    def __repr__(self) -> str:

        return (

            f"<FinancialDocument("

            f"company_id='{self.company_id}', "

            f"file_name='{self.file_name}', "

            f"type='{self.document_type}', "

            f"status='{self.status}')>"

        )