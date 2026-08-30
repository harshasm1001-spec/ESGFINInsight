from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
    DateTime,
    Float,
    Integer,
)

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.database.session import Base



class FinancialScore(Base):

    __tablename__ = "financial_scores"



    id: Mapped[int] = mapped_column(

        Integer,

        primary_key=True,

        index=True

    )



    document_id: Mapped[int] = mapped_column(

        Integer,

        nullable=False

    )



    current_ratio_score: Mapped[float] = mapped_column(

        Float,

        nullable=True

    )



    cash_ratio_score: Mapped[float] = mapped_column(

        Float,

        nullable=True

    )



    net_profit_margin_score: Mapped[float] = mapped_column(

        Float,

        nullable=True

    )



    roa_score: Mapped[float] = mapped_column(

        Float,

        nullable=True

    )



    debt_to_equity_score: Mapped[float] = mapped_column(

        Float,

        nullable=True

    )



    asset_turnover_score: Mapped[float] = mapped_column(

        Float,

        nullable=True

    )



    financial_compliance_score: Mapped[float] = mapped_column(

        Float,

        nullable=False

    )



    created_at: Mapped[datetime] = mapped_column(

        DateTime(timezone=True),

        server_default=func.now(),

        nullable=False

    )



    def __repr__(self) -> str:

        return (

            f"<FinancialScore("
            f"document_id='{self.document_id}', "
            f"score='{self.financial_compliance_score}')>"

        )