import hashlib
from datetime import UTC, datetime, timedelta

from app.models import CardProgress
from app.services.book_service import BookService, file_sha256
from app.services.fsrs_service import apply_rating, rating_from


def test_doc_skipped(tmp_path):
    p = tmp_path / "a.doc"
    p.write_bytes(b"x")
    svc = BookService(route=tmp_path)
    assert svc.parse_books([p]) == []
    assert svc.list_books() == [p]


def test_hash_stable(tmp_path):
    p = tmp_path / "a.txt"
    p.write_bytes(b"hi")
    assert file_sha256(p) == hashlib.sha256(b"hi").hexdigest()


def test_suggested_rating():
    assert rating_from(0.2) == 1
    assert rating_from(0.6) == 2
    assert rating_from(0.9) == 3
    assert rating_from(0.9, 5) == 4
    assert rating_from(0.2, 5) == 1  # a wrong answer is never "Easy"


def test_repeated_good_graduates():
    """Regression: the learning step was lost, so "Good" repeated every 10 minutes."""
    progress = CardProgress(card_id=1, reps=0, lapses=0)
    now = datetime(2026, 1, 1, tzinfo=UTC)
    apply_rating(progress, 3, now=now)
    assert progress.due_at - now == timedelta(minutes=10)
    now = progress.due_at
    apply_rating(progress, 3, now=now)
    assert progress.due_at - now >= timedelta(days=1)
    assert progress.state == 2 and progress.reps == 2


def test_forgetting_a_learned_card_counts_a_lapse():
    progress = CardProgress(card_id=1, reps=0, lapses=0)
    apply_rating(progress, 4)
    assert progress.state == 2
    apply_rating(progress, 1, now=progress.due_at)
    assert progress.lapses == 1 and progress.state == 3
