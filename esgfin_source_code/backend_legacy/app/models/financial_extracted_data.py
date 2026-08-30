from __future__ import annotations


from sqlalchemy import (
    Integer,
    String,
    Float,
    Text,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)

from app.database.session import Base




class FinancialExtractedData(Base):

    __tablename__ = "financial_extracted_data"



    id: Mapped[int] = mapped_column(

        Integer,

        primary_key=True,

        index=True,

    )



    # Company level link
    # Example:
    # Britannia = company_id 2
    #
    # Both Income Excel and Balance Sheet Excel
    # extraction will be stored under this ID

    company_id: Mapped[int] = mapped_column(

        Integer,

        nullable=False,

        index=True,

    )



    metric_name: Mapped[str] = mapped_column(

        String(100),

        nullable=False,

    )



    extracted_value: Mapped[float] = mapped_column(

        Float,

        nullable=False,

    )



    unit: Mapped[str] = mapped_column(

        String(50),

        default="Crores",

        nullable=False,

    )



    evidence_text: Mapped[str | None] = mapped_column(

        Text,

        nullable=True,

    )



    confidence_score: Mapped[float] = mapped_column(

        Float,

        default=0.98,

        nullable=False,

    )