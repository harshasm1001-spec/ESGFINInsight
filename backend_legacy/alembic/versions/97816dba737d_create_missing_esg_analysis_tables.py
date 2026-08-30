"""create_missing_esg_qualitative_analysis_table"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "97816dba737d"

down_revision: Union[str, Sequence[str], None] = "0d0594a1eb8e"

branch_labels = None

depends_on = None



def upgrade() -> None:

    op.create_table(

        "esg_qualitative_analysis",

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
            server_default=sa.text("now()")
        )

    )



def downgrade() -> None:

    op.drop_table(
        "esg_qualitative_analysis"
    )