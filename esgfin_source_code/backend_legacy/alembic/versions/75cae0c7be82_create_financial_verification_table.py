"""create financial verification table

Revision ID: 75cae0c7be82
Revises: 7563e0cd584a
Create Date: 2026-07-24 17:03:07.371674

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa



# revision identifiers

revision: str = "75cae0c7be82"

down_revision: Union[str, Sequence[str], None] = "7563e0cd584a"

branch_labels = None

depends_on = None





def upgrade() -> None:


    op.create_table(

        "financial_verification",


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

            "recommendation_id",

            sa.Integer(),

            nullable=False

        ),


        sa.Column(

            "ai_status",

            sa.String(length=50),

            nullable=False,

            server_default="Generated"

        ),


        sa.Column(

            "analyst_status",

            sa.String(length=50),

            nullable=False,

            server_default="Pending"

        ),


        sa.Column(

            "analyst_comment",

            sa.Text(),

            nullable=True

        ),


        sa.Column(

            "verified_by",

            sa.Integer(),

            nullable=True

        ),


        sa.Column(

            "verified_at",

            sa.DateTime(),

            nullable=True

        ),


        sa.Column(

            "created_at",

            sa.DateTime(),

            server_default=sa.text("now()"),

            nullable=False

        ),


        sa.ForeignKeyConstraint(

            ["company_id"],

            ["companies.id"]

        ),


        sa.ForeignKeyConstraint(

            ["recommendation_id"],

            ["financial_recommendations.id"]

        ),


        sa.PrimaryKeyConstraint(

            "id"

        )

    )





    op.create_index(

        "ix_financial_verification_id",

        "financial_verification",

        ["id"],

        unique=False

    )







def downgrade() -> None:


    op.drop_index(

        "ix_financial_verification_id",

        table_name="financial_verification"

    )


    op.drop_table(

        "financial_verification"

    )