
"""initial migration

Revision ID: e4e8d377a075
Revises: b92a32f24d71
Create Date: 2025-11-20 11:27:36.344955

"""

from alembic import op
import sqlalchemy as sa
import sqlmodel

# revision identifiers, used by Alembic.
revision = 'e4e8d377a075'
down_revision = 'b92a32f24d71'
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
