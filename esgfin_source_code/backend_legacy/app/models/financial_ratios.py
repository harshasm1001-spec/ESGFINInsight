from __future__ import annotations


from sqlalchemy import (
    Integer,
    Float,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)


from app.database.session import Base





class FinancialRatio(Base):


    __tablename__ = "financial_ratios"



    id: Mapped[int] = mapped_column(

        Integer,

        primary_key=True,

        index=True

    )



    company_id: Mapped[int] = mapped_column(

        Integer,

        nullable=False,

        index=True

    )



    current_ratio: Mapped[float] = mapped_column(

        Float,

        nullable=False

    )



    cash_ratio: Mapped[float] = mapped_column(

        Float,

        nullable=False

    )



    net_profit_margin: Mapped[float] = mapped_column(

        Float,

        nullable=False

    )



    return_on_assets: Mapped[float] = mapped_column(

        Float,

        nullable=False

    )



    debt_to_equity_ratio: Mapped[float] = mapped_column(

        Float,

        nullable=False

    )



    asset_turnover_ratio: Mapped[float] = mapped_column(

        Float,

        nullable=False

    )