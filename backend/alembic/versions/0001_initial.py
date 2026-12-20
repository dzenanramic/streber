"""initial + fsrs + indexed_books + review_logs"""
from alembic import op
import sqlalchemy as sa
revision="0001"; down_revision=None; branch_labels=None; depends_on=None
def upgrade():
    bind=op.get_bind(); insp=sa.inspect(bind)
    if "flashcards" not in insp.get_table_names():
        op.create_table("flashcards",sa.Column("id",sa.Integer,primary_key=True),sa.Column("subject",sa.String),sa.Column("question",sa.String),sa.Column("answers",sa.JSON),sa.Column("content_hash",sa.String))
    cols={c["name"] for c in sa.inspect(bind).get_columns("flashcards")}
    for n,t in [("stability",sa.Float),("difficulty",sa.Float),("elapsed_days",sa.Integer),("scheduled_days",sa.Integer),("reps",sa.Integer),("lapses",sa.Integer),("state",sa.Integer),("last_review",sa.DateTime(timezone=True)),("due_at",sa.DateTime(timezone=True))]:
        if n not in cols: op.add_column("flashcards",sa.Column(n,t,nullable=True))
    if "indexed_books" not in insp.get_table_names():
        op.create_table("indexed_books",sa.Column("id",sa.Integer,primary_key=True),sa.Column("file_path",sa.String,unique=True),sa.Column("file_name",sa.String),sa.Column("content_hash",sa.String),sa.Column("indexed_at",sa.DateTime(timezone=True),server_default=sa.func.now()))
    if "review_logs" not in insp.get_table_names():
        op.create_table("review_logs",sa.Column("id",sa.Integer,primary_key=True),sa.Column("card_id",sa.Integer,sa.ForeignKey("flashcards.id",ondelete="CASCADE")),sa.Column("rating",sa.Integer),sa.Column("user_answer",sa.String),sa.Column("probability",sa.Float),sa.Column("score",sa.Integer),sa.Column("reviewed_at",sa.DateTime(timezone=True),server_default=sa.func.now()))
def downgrade():
    op.drop_table("review_logs"); op.drop_table("indexed_books")
