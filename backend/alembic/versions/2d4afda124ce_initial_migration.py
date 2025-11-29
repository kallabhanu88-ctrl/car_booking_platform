
"""initial migration

Revision ID: 2d4afda124ce
Revises: dd52c531740b
Create Date: 2025-11-20 11:05:35.033596

"""

from alembic import op
import sqlalchemy as sa
import sqlmodel

# revision identifiers, used by Alembic.
revision = '2d4afda124ce'
down_revision = 'dd52c531740b'
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
