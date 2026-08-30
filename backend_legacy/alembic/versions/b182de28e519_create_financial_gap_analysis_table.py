"""create financial gap analysis table

Revision ID: b182de28e519
Revises: f0fc775342ea
Create Date: 2026-07-24

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "b182de28e519"

down_revision: Union[str, Sequence[str], None] = "f0fc775342ea"

branch_labels = None

depends_on = None



def upgrade() -> None:


    op.create_table(

        "financial_gap_analysis",

        sa.Column(

            "id",

            sa.Integer(),

            nullable=False

        ),

        sa.Column(

            "company_id",

            sa.Integer(),

            nullable=False

        ),

        sa.Column(

            "ratio_name",

            sa.String(length=100),

            nullable=False

        ),

        sa.Column(

            "ratio_value",

            sa.Float(),

            nullable=True

        ),

        sa.Column(

            "score",

            sa.Float(),

            nullable=True

        ),

        sa.Column(

            "status",

            sa.String(length=50),

            nullable=False

        ),

        sa.Column(

            "gap_description",

            sa.Text(),

            nullable=True

        ),

        sa.Column(

            "recommendation",

            sa.Text(),

            nullable=True

        ),

        sa.Column(

            "created_at",

            sa.DateTime(),

            nullable=True

        ),

        sa.PrimaryKeyConstraint(

            "id"

        )

    )





def downgrade() -> None:


    op.drop_table(

        "financial_gap_analysis"

    )