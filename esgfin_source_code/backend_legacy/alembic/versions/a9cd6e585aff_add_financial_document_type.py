"""add financial document type

Revision ID: a9cd6e585aff
Revises: 310362fc7d1e
Create Date: 2026-07-24

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers

revision: str = "a9cd6e585aff"

down_revision: Union[str, Sequence[str], None] = "310362fc7d1e"

branch_labels = None

depends_on = None



def upgrade() -> None:


    # Add company reference

    op.add_column(

        "financial_documents",

        sa.Column(

            "company_id",

            sa.Integer(),

            nullable=False

        )

    )


    # Identify financial document type

    op.add_column(

        "financial_documents",

        sa.Column(

            "document_type",

            sa.String(length=50),

            nullable=False

        )

    )





def downgrade() -> None:


    op.drop_column(

        "financial_documents",

        "document_type"

    )


    op.drop_column(

        "financial_documents",

        "company_id"

    )