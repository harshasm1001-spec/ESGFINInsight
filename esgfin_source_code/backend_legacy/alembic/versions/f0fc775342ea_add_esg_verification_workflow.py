"""add esg verification workflow

Revision ID: f0fc775342ea
Revises: a9cd6e585aff
Create Date: 2026-07-24

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa



revision: str = "f0fc775342ea"

down_revision: Union[str, Sequence[str], None] = "a9cd6e585aff"

branch_labels = None

depends_on = None



def upgrade() -> None:


    op.create_table(

        "esg_verification",

        sa.Column(

            "id",

            sa.Integer(),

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

            nullable=False

        ),

        sa.Column(

            "ai_status",

            sa.String(length=50),

            nullable=False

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

        sa.PrimaryKeyConstraint(

            "id"

        )

    )





def downgrade() -> None:


    op.drop_table(

        "esg_verification"

    )