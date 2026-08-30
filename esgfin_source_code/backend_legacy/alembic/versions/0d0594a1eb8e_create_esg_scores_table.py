"""create esg scores table

Revision ID: 0d0594a1eb8e
Revises: 3703e1a56089
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "0d0594a1eb8e"

down_revision: Union[str, Sequence[str], None] = "3703e1a56089"

branch_labels = None
depends_on = None


def upgrade() -> None:

    pass



def downgrade() -> None:

    pass