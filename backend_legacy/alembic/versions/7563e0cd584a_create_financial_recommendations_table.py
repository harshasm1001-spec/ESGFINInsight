"""create financial recommendations table

Revision ID: 7563e0cd584a
Revises: b182de28e519
Create Date: 2026-07-24

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa



revision: str = "7563e0cd584a"

down_revision: Union[str, Sequence[str], None] = "b182de28e519"

branch_labels = None

depends_on = None



def upgrade() -> None:


    op.create_table(

        "financial_recommendations",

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

            "gap_id",

            sa.Integer(),

            nullable=False

        ),

        sa.Column(

            "recommendation_type",

            sa.String(length=100),

            nullable=False

        ),

        sa.Column(

            "recommendation_text",

            sa.Text(),

            nullable=False

        ),

        sa.Column(

            "priority",

            sa.String(length=50),

            nullable=False

        ),

        sa.Column(

            "created_at",

            sa.DateTime(),

            server_default=sa.text("now()"),

            nullable=False

        ),

        sa.PrimaryKeyConstraint(

            "id"

        )

    )





def downgrade() -> None:


    op.drop_table(

        "financial_recommendations"

    )