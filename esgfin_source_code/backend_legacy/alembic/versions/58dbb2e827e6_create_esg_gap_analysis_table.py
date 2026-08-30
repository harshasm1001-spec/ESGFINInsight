"""create_esg_gap_analysis_table

Revision ID: 58dbb2e827e6
Revises: 97816dba737d
Create Date: 2026-07-24 13:46:22.216391

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "58dbb2e827e6"

down_revision: Union[str, Sequence[str], None] = "97816dba737d"

branch_labels = None

depends_on = None



def upgrade() -> None:
    """Upgrade schema."""

    op.create_table(

        "esg_gap_analysis",

        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True,
            nullable=False,
        ),

        sa.Column(
            "document_id",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "variable_id",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "status",
            sa.String(length=50),
            nullable=False,
        ),

        sa.Column(
            "gap_description",
            sa.Text(),
            nullable=True,
        ),

        sa.Column(
            "recommendation",
            sa.Text(),
            nullable=True,
        ),

        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),

    )



def downgrade() -> None:
    """Downgrade schema."""

    op.drop_table(
        "esg_gap_analysis"
    )