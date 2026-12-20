"""FSRS scheduling helpers (Jev probability -> FSRS Rating)."""


def rating_from(probability, score=None):
    if score is not None and score >= 5:
        return 4  # Easy
    if probability >= 0.8:
        return 3  # Good
    if probability >= 0.5:
        return 2  # Hard
    return 1  # Again


def apply_rating(card, rating, retention=0.9):
    from fsrs import Card as FsrsCard
    from fsrs import Scheduler, State

    fc = FsrsCard()
    # Restore persisted state (DB stores 0=New, which this fsrs version lacks,
    # and Review requires stability) so repeat reviews aren't treated as fresh.
    if card.stability is not None and card.state in (1, 2, 3):
        fc.state = State(card.state)
    if card.stability is not None:
        fc.stability = card.stability
    if card.difficulty is not None:
        fc.difficulty = card.difficulty
    if card.last_review:
        fc.last_review = card.last_review
    if card.due_at:
        fc.due = card.due_at
    new, _log = Scheduler(desired_retention=retention).review_card(fc, rating)
    card.stability = new.stability
    card.difficulty = new.difficulty
    card.elapsed_days = vars(new).get("elapsed_days")
    card.scheduled_days = vars(new).get("scheduled_days")
    card.reps = getattr(new, "reps", (card.reps or 0) + 1)
    card.lapses = getattr(new, "lapses", (card.lapses or 0) + (1 if rating == 1 else 0))
    card.state = int(new.state.value) if hasattr(new.state, "value") else int(new.state)
    card.last_review = new.last_review
    card.due_at = new.due
    return new
