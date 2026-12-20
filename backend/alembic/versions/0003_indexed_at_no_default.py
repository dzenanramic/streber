"""indexed_at: drop server_default so unindexed books stay NULL"""
import sqlalchemy as sa
from alembic import op

revision = "0003"; down_revision = "0002"; branch_labels = None; depends_on = None

def upgrade():
    op.alter_column("indexed_books", "indexed_at", existing_type=sa.DateTime(timezone=True), server_default=None)

def downgrade():
    op.alter_column("indexed_books", "indexed_at", existing_type=sa.DateTime(timezone=True), server_default=sa.func.now())
