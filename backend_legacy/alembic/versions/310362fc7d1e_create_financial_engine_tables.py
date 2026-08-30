"""create financial engine tables

Revision ID: 310362fc7d1e
Revises: 58dbb2e827e6
Create Date: 2026-07-24

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa



revision: str = "310362fc7d1e"

down_revision: Union[str, Sequence[str], None] = "58dbb2e827e6"

branch_labels = None

depends_on = None



def upgrade() -> None:


    # -------------------------------------
    # Financial Documents
    # -------------------------------------

    op.create_table(

        "financial_documents",

        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True
        ),

        sa.Column(
            "document_id",
            sa.Integer(),
            nullable=False
        ),

        sa.Column(
            "file_name",
            sa.String(length=255),
            nullable=False
        ),

        sa.Column(
            "file_type",
            sa.String(length=50),
            nullable=False
        ),

        sa.Column(
            "status",
            sa.String(length=50),
            nullable=False
        ),

        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False
        )

    )


    op.create_index(
        "ix_financial_documents_id",
        "financial_documents",
        ["id"]
    )



    # -------------------------------------
    # Financial Extracted Data
    # -------------------------------------

    op.create_table(

        "financial_extracted_data",

        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True
        ),

        sa.Column(
            "document_id",
            sa.Integer(),
            nullable=False
        ),

        sa.Column(
            "metric_name",
            sa.String(length=255),
            nullable=False
        ),

        sa.Column(
            "extracted_value",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "unit",
            sa.String(length=50),
            nullable=True
        ),

        sa.Column(
            "sheet_name",
            sa.String(length=255),
            nullable=True
        ),

        sa.Column(
            "row_reference",
            sa.String(length=100),
            nullable=True
        ),

        sa.Column(
            "evidence_text",
            sa.Text(),
            nullable=True
        ),

        sa.Column(
            "confidence_score",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False
        )

    )


    op.create_index(
        "ix_financial_extracted_data_id",
        "financial_extracted_data",
        ["id"]
    )



    # -------------------------------------
    # Financial Ratios
    # -------------------------------------

    op.create_table(

        "financial_ratios",

        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True
        ),

        sa.Column(
            "document_id",
            sa.Integer(),
            nullable=False
        ),

        sa.Column(
            "current_ratio",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "cash_ratio",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "net_profit_margin",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "return_on_assets",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "debt_to_equity_ratio",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "asset_turnover_ratio",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False
        )

    )


    op.create_index(
        "ix_financial_ratios_id",
        "financial_ratios",
        ["id"]
    )



    # -------------------------------------
    # Financial Scores
    # -------------------------------------

    op.create_table(

        "financial_scores",

        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True
        ),

        sa.Column(
            "document_id",
            sa.Integer(),
            nullable=False
        ),

        sa.Column(
            "current_ratio_score",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "cash_ratio_score",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "net_profit_margin_score",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "roa_score",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "debt_to_equity_score",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "asset_turnover_score",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "financial_compliance_score",
            sa.Float(),
            nullable=False
        ),

        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False
        )

    )


    op.create_index(
        "ix_financial_scores_id",
        "financial_scores",
        ["id"]
    )



def downgrade() -> None:


    op.drop_index(
        "ix_financial_scores_id",
        table_name="financial_scores"
    )

    op.drop_table(
        "financial_scores"
    )


    op.drop_index(
        "ix_financial_ratios_id",
        table_name="financial_ratios"
    )

    op.drop_table(
        "financial_ratios"
    )


    op.drop_index(
        "ix_financial_extracted_data_id",
        table_name="financial_extracted_data"
    )

    op.drop_table(
        "financial_extracted_data"
    )


    op.drop_index(
        "ix_financial_documents_id",
        table_name="financial_documents"
    )

    op.drop_table(
        "financial_documents"
    )