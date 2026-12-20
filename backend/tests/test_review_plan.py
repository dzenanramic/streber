import hashlib

from app.services.book_service import BookService, file_sha256
from app.services.fsrs_service import apply_rating, rating_from


def test_doc_skipped(tmp_path):
    p=tmp_path/"a.doc"; p.write_bytes(b"x")
    svc=BookService(route=tmp_path)
    assert svc.parse_books([p])==[]
    assert svc.list_books()==[p]

def test_hash_stable(tmp_path):
    p=tmp_path/"a.txt"; p.write_bytes(b"hi")
    assert file_sha256(p)==hashlib.sha256(b"hi").hexdigest()

def test_rating_mapping():
    assert rating_from(0.9)==3 and rating_from(0.6)==2 and rating_from(0.1)==1 and rating_from(0.9,score=5)==4

def test_fsrs_apply():
    class C: stability=difficulty=elapsed_days=scheduled_days=None; reps=lapses=state=0; last_review=due_at=None
    c=C(); apply_rating(c,3)
    assert c.reps>=1 and c.due_at is not None
