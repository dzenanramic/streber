"""FSRS scheduling: AI grade -> suggested rating, rating -> next review."""

from datetime import UTC, datetime

from fsrs import Card as FsrsCard
from fsrs import Rating, Scheduler, State


def rating_from(probability, score=None) -> int:
    """Suggested rating only; the student has the final word."""
    if probability < 0.5:
        return 1  # Again
    if score is not None and score >= 5 and probability >= 0.8:
        return 4  # Easy
    if probability >= 0.8:
        return 3  # Good
    return 2  # Hard


def _aware(value: datetime | None) -> datetime | None:
    if value is not None and value.tzinfo is None:
        return value.replace(tzinfo=UTC)
    return value


def apply_rating(progress, rating: int, retention: float = 0.9, now: datetime | None = None):
    """Advance a CardProgress in place.

    The learning step has to be restored too: without it every "Good" on a
    learning card started again at step 0 and came back in 10 minutes forever.
    """
    now = now or datetime.now(UTC)
    card = FsrsCard()
    if progress.stability is not None:
        card.state = State(progress.state)
        card.step = None if card.state == State.Review else (progress.step or 0)
        card.stability = progress.stability
        card.difficulty = progress.difficulty
        card.last_review = _aware(progress.last_review)
        card.due = _aware(progress.due_at) or now
    was_review = progress.stability is not None and progress.state == State.Review.value
    new, _log = Scheduler(desired_retention=retention).review_card(card, Rating(rating), now)
    progress.state = new.state.value
    progress.step = new.step
    progress.stability = new.stability
    progress.difficulty = new.difficulty
    progress.last_review = new.last_review
    progress.due_at = new.due
    progress.reps = (progress.reps or 0) + 1
    progress.lapses = (progress.lapses or 0) + (1 if was_review and rating == 1 else 0)
    progress.first_reviewed_at = progress.first_reviewed_at or now
    return progress
