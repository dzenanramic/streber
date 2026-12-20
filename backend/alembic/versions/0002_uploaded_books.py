"""extend indexed_books with upload tracking fields"""
import sqlalchemy as sa
from alembic import op

revision = "0002"; down_revision = "0001"; branch_labels = None; depends_on = None

def upgrade():
    cols = {c["name"] for c in sa.inspect(op.get_bind()).get_columns("indexed_books")}
    for name, col in [("size_bytes", sa.Column("size_bytes", sa.Integer, nullable=True)),
                      ("subject", sa.Column("subject", sa.String, nullable=True)),
                      ("chunk_count", sa.Column("chunk_count", sa.Integer, server_default="0"))]:
        if name not in cols: op.add_column("indexed_books", col)

def downgrade():
    for name in ("chunk_count", "subject", "size_bytes"):
        op.drop_column("indexed_books", name)
