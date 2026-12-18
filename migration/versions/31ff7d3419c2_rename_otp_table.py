"""Rename OTP table

Revision ID: 31ff7d3419c2
Revises: 93cef1667ae0
Create Date: 2026-12-18 17:23:23.152539

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '31ff7d3419c2'
down_revision: Union[str, Sequence[str], None] = '93cef1667ae0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.rename_table("All_OTP's","All_OTP")


def downgrade() -> None:
    op.rename_table("All_OTP","All_OTP's")
