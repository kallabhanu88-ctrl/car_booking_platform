
"""initial migration

Revision ID: b92a32f24d71
Revises: 2d4afda124ce
Create Date: 2025-11-20 11:13:52.913356

"""

from alembic import op
import sqlalchemy as sa
import sqlmodel

# revision identifiers, used by Alembic.
revision = 'b92a32f24d71'
down_revision = '2d4afda124ce'
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
