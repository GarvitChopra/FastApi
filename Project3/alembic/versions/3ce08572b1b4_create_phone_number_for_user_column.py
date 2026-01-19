"""create phone number for user column

Revision ID: 3ce08572b1b4
Revises: 128d40f451bb
Create Date: 2026-01-18 13:42:52.060625

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3ce08572b1b4'
down_revision: Union[str, Sequence[str], None] = '128d40f451bb'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
