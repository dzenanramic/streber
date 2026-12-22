"""card progress, book sections, facts, card provenance (additive only)"""

import sqlalchemy as sa
from alembic import op

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None

CARD_COLUMNS = [
    ("report_note", sa.String),
    ("page", sa.Integer),
    ("passage", sa.String),
    ("quote_en", sa.String),
    ("question_en", sa.String),
    ("answer_en", sa.String),
    ("importance", sa.Integer),
    ("translator", sa.String),
    ("embedding", sa.JSON),
]


def upgrade():
    op.create_table(
        "book_sections",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("book_hash", sa.String(64), nullable=False, index=True),
        sa.Column("book_name", sa.String, nullable=False),
        sa.Column("chapter_no", sa.Integer, nullable=False),
        sa.Column("chapter_title", sa.String, nullable=False),
        sa.Column("title", sa.String, nullable=False),
        sa.Column("position", sa.Integer, nullable=False),
        sa.Column("page_start", sa.Integer, nullable=False),
        sa.Column("page_end", sa.Integer, nullable=False),
        sa.Column("text", sa.Text, nullable=False),
        sa.Column("page_offsets", sa.JSON, nullable=False),
        sa.Column("facts_extracted_at", sa.DateTime(timezone=True)),
        sa.UniqueConstraint("book_hash", "position"),
    )
    op.create_table(
        "card_facts",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("section_id", sa.Integer,
                  sa.ForeignKey("book_sections.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("fact_en", sa.String, nullable=False),
        sa.Column("quote_en", sa.String, nullable=False),
        sa.Column("importance", sa.Integer, nullable=False),
        sa.Column("page", sa.Integer),
        sa.Column("status", sa.String, nullable=False, server_default="pending"),
        sa.Column("drop_reason", sa.String),
    )
    op.add_column("flashcards", sa.Column("status", sa.String, nullable=False, server_default="active"))
    op.add_column("flashcards", sa.Column(
        "section_id", sa.Integer, sa.ForeignKey("book_sections.id", ondelete="SET NULL")))
    for name, type_ in CARD_COLUMNS:
        op.add_column("flashcards", sa.Column(name, type_, nullable=True))
    op.create_table(
        "card_progress",
        sa.Column("card_id", sa.Integer,
                  sa.ForeignKey("flashcards.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("state", sa.Integer, nullable=False, server_default="1"),
        sa.Column("step", sa.Integer),
        sa.Column("stability", sa.Float),
        sa.Column("difficulty", sa.Float),
        sa.Column("reps", sa.Integer, nullable=False, server_default="0"),
        sa.Column("lapses", sa.Integer, nullable=False, server_default="0"),
        sa.Column("last_review", sa.DateTime(timezone=True)),
        sa.Column("due_at", sa.DateTime(timezone=True), index=True),
        sa.Column("first_reviewed_at", sa.DateTime(timezone=True), index=True),
    )
    # Carry over any existing review state. The old flashcards columns are left
    # in place (unused) so this migration destroys nothing.
    op.execute(
        "INSERT INTO card_progress (card_id, state, step, stability, difficulty, reps, lapses,"
        " last_review, due_at, first_reviewed_at) "
        "SELECT id, CASE WHEN state IN (1,2,3) THEN state ELSE 1 END,"
        " CASE WHEN state = 2 THEN NULL ELSE 0 END, stability, difficulty,"
        " COALESCE(reps, 0), COALESCE(lapses, 0), last_review, due_at, last_review "
        "FROM flashcards WHERE last_review IS NOT NULL"
    )


def downgrade():
    op.drop_table("card_progress")
    for name, _ in reversed(CARD_COLUMNS):
        op.drop_column("flashcards", name)
    op.drop_column("flashcards", "section_id")
    op.drop_column("flashcards", "status")
    op.drop_table("card_facts")
    op.drop_table("book_sections")
