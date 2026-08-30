"""create_esg_assessment_and_evidence_tables

Revision ID: 042b4f96cda4
Revises: 4727705156d1
Create Date: 2026-07-23 22:53:22.884327

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers
revision: str = "042b4f96cda4"

down_revision: Union[str, Sequence[str], None] = "4727705156d1"

branch_labels = None

depends_on = None



def upgrade() -> None:


    # -----------------------------------------
    # ESG Assessments Table
    # -----------------------------------------

    op.create_table(

        "esg_assessments",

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

            "company_id",

            sa.Integer(),

            nullable=False

        ),

        sa.Column(

            "assessment_status",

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



    op.create_index(

        "ix_esg_assessments_id",

        "esg_assessments",

        ["id"],

        unique=False

    )





    # -----------------------------------------
    # ESG Evidence Table
    # -----------------------------------------

    op.create_table(

        "esg_evidence",

        sa.Column(

            "id",

            sa.Integer(),

            nullable=False

        ),

        sa.Column(

            "assessment_id",

            sa.Integer(),

            nullable=False

        ),

        sa.Column(

            "document_id",

            sa.Integer(),

            nullable=False

        ),

        sa.Column(

            "page_number",

            sa.Integer(),

            nullable=True

        ),

        sa.Column(

            "evidence_type",

            sa.String(length=50),

            nullable=True

        ),

        sa.Column(

            "extracted_text",

            sa.Text(),

            nullable=True

        ),

        sa.Column(

            "extracted_value",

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

            sa.DateTime(),

            server_default=sa.text("now()"),

            nullable=False

        ),


        sa.PrimaryKeyConstraint(

            "id"

        )

    )



    op.create_index(

        "ix_esg_evidence_id",

        "esg_evidence",

        ["id"],

        unique=False

    )





def downgrade() -> None:


    op.drop_index(

        "ix_esg_evidence_id",

        table_name="esg_evidence"

    )


    op.drop_table(

        "esg_evidence"

    )


    op.drop_index(

        "ix_esg_assessments_id",

        table_name="esg_assessments"

    )


    op.drop_table(

        "esg_assessments"

    )