"""past exam cards can be filed under a textbook chapter"""

import sqlalchemy as sa

from alembic import op

revision = "0006"
down_revision = "0005"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("flashcards", sa.Column("chapter_book_hash", sa.String))
    op.add_column("flashcards", sa.Column("chapter_no", sa.Integer))


def downgrade():
    op.drop_column("flashcards", "chapter_no")
    op.drop_column("flashcards", "chapter_book_hash")
