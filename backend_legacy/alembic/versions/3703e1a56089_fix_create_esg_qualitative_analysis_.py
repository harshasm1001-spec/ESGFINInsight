"""create esg qualitative analysis table

Revision ID: 3703e1a56089
Revises: a202e8c5a291
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "3703e1a56089"

down_revision: Union[str, Sequence[str], None] = "a202e8c5a291"

branch_labels = None
depends_on = None


def upgrade() -> None:

    op.create_table(
        "esg_qualitative_analysis",

        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True,
            nullable=False
        ),

        sa.Column(
            "document_id",
            sa.Integer(),
            nullable=False
        ),

        sa.Column(
            "variable_id",
            sa.Integer(),
            nullable=True
        ),

        sa.Column(
            "category",
            sa.String(50),
            nullable=True
        ),

        sa.Column(
            "detected_keyword",
            sa.String(255),
            nullable=True
        ),

        sa.Column(
            "evidence_text",
            sa.Text(),
            nullable=True
        ),

        sa.Column(
            "page_number",
            sa.Integer(),
            nullable=True
        ),

        sa.Column(
            "sentiment",
            sa.String(50),
            nullable=True
        ),

        sa.Column(
            "confidence_score",
            sa.Float(),
            nullable=True
        ),

        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=True
        )
    )


def downgrade() -> None:

    op.drop_table("esg_qualitative_analysis")