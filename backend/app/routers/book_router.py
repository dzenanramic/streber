import asyncio
from datetime import UTC, datetime
from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile
from sqlalchemy.exc import SQLAlchemyError

from ..config import Settings, get_settings
from ..database import get_db
from ..dependencies.book_dependencies import get_book_service
from ..logging_config import get_logger
from ..models.book_section import BookSection
from ..models.indexed_book import IndexedBook
from ..services.book_service import UploadRejected, save_uploaded_book

logger = get_logger(__name__)
router = APIRouter(prefix="/books", tags=["books"])


def _allowed(settings: Settings):
    return tuple(e.lower() for e in settings.allowed_book_extensions) if getattr(settings, "allowed_book_extensions", None) else (".pdf", ".docx")


def _refuse_if_imported(db, digest: str):
    if db.query(BookSection.id).filter_by(book_hash=digest).first():
        raise HTTPException(409, "Ova knjiga je uvezena po poglavljima i kartice su vezane za nju. Ne može se obrisati ovdje.")


@router.get("/")
def list_books(service=Depends(get_book_service), db=Depends(get_db)):
    files = service.list_books()
    rows = {}
    try:
        rows = {r.file_path: r for r in db.query(IndexedBook).all()}
        by_name = {r.file_name: r for r in rows.values()}
        by_hash = {r.content_hash: r for r in rows.values() if r.content_hash}
    except SQLAlchemyError:  # listing must work without DB
        db.rollback(); by_name = {}; by_hash = {}
    from ..services.book_service import file_sha256
    books = []
    seen_names = set()
    for f in files:
        r = rows.get(str(f)) or rows.get(f"books/{f.name}") or by_name.get(f.name)
        if r is None:
            try: r = by_hash.get(file_sha256(f))
            except OSError: r = None
        seen_names.add(f.name)
        books.append({
            "id": r.id if r else None, "file_name": f.name, "file_path": (r.file_path if r else f"books/{f.name}"),
            "suffix": f.suffix, "size_bytes": (r.size_bytes if r and r.size_bytes else f.stat().st_size),
            "content_hash": r.content_hash if r else None,
            "indexed": bool(r and r.indexed_at), "indexed_at": r.indexed_at.isoformat() if r and r.indexed_at else None,
            "chunk_count": r.chunk_count if r else 0, "on_disk": True,
        })
    # DB-only books (e.g. second device synced via Neon, files not copied yet)
    for r in rows.values():
        if r.file_name not in seen_names:
            books.append({
                "id": r.id, "file_name": r.file_name, "file_path": r.file_path,
                "suffix": Path(r.file_name).suffix, "size_bytes": r.size_bytes or 0,
                "content_hash": r.content_hash,
                "indexed": bool(r.indexed_at), "indexed_at": r.indexed_at.isoformat() if r.indexed_at else None,
                "chunk_count": r.chunk_count or 0, "on_disk": False,
            })
    return {"files": len(books), "file_names": [b["file_name"] for b in books], "books": books}


@router.post("/index")
def index_books(service=Depends(get_book_service), db=Depends(get_db)):
    files = service.list_books()
    _, documents, skipped = service.index_books(files, db=db)
    return {"Status": "Success", "files": len(files), "documents": len(documents), "skipped_unchanged": skipped,
            "file_names": [f.name for f in files],
            "message": f"Indeksirano {len(documents)} dokumenata, preskočeno nepromijenjenih {skipped}."}


@router.post("/upload", status_code=201)
async def upload_books(files: list[UploadFile] = File(...), service=Depends(get_book_service),
                       settings: Settings = Depends(get_settings), db=Depends(get_db)):
    """Upload 1+ books to data/books/, dedup by SHA-256, auto-index (best effort)."""
    dest = Path(service.roots()[-1]); dest.mkdir(parents=True, exist_ok=True)
    limit = getattr(settings, "max_upload_bytes", None) or settings.max_book_bytes
    results = []
    for upload in files:
        try:
            saved = await save_uploaded_book(upload, dest, limit, allowed=_allowed(settings), db=db)
        except UploadRejected as e:
            raise HTTPException(e.status_code, e.detail) from e
        result = {**saved, "status": "duplicate" if saved["duplicate"] else "saved", "indexed": False, "error": None}
        if not saved["duplicate"]:
            try:
                chunks = await asyncio.to_thread(service.index_single_book, Path(saved["file_path"]), db=None)
                result["indexed"] = True; result["chunk_count"] = chunks
                row = db.query(IndexedBook).filter_by(file_name=saved["file_name"]).first()
                if row: row.chunk_count = chunks; row.indexed_at = datetime.now(UTC); db.commit()
            except Exception:
                logger.exception("Auto-index failed for %s", saved["file_name"])
                result["error"] = "Indeksiranje nije uspjelo — pogledajte server log."
        results.append(result)
    return {"uploaded": results, "count": len(results)}


@router.delete("/{book_id}")
def delete_book_by_id(book_id: int, service=Depends(get_book_service), db=Depends(get_db)):
    row = db.query(IndexedBook).filter_by(id=book_id).first()
    if not row: raise HTTPException(404, "Knjiga nije pronađena")
    _refuse_if_imported(db, row.content_hash)
    path = Path(row.file_path)
    if not path.is_absolute(): path = next((Path(r)/path.name for r in service.roots() if (Path(r)/path.name).exists()), Path(service.roots()[-1])/path.name)
    digest, fname = row.content_hash, row.file_name
    vectors_deleted = False
    try:
        service.vector_repository.delete_vectors_by_hash(digest); vectors_deleted = True
    except Exception: logger.exception("Vector deletion failed for %s", fname)
    db.delete(row); db.commit()
    if path.is_file(): path.unlink()
    return {"deleted": fname, "id": book_id, "vectors_deleted": vectors_deleted}


@router.delete("/")
def delete_book(name: str = Query(...), service=Depends(get_book_service), db=Depends(get_db)):
    roots = [Path(r).resolve() for r in service.roots()]
    for root in roots:
        cand = (root / Path(name).name).resolve()
        if cand.parent == root and cand.is_file():
            row = db.query(IndexedBook).filter_by(file_name=cand.name).first()
            if row:
                _refuse_if_imported(db, row.content_hash)
                try: service.vector_repository.delete_vectors_by_hash(row.content_hash)
                except Exception: logger.exception("Vector deletion failed for %s", cand.name)
                db.delete(row); db.commit()
            cand.unlink(); return {"deleted": cand.name}
    raise HTTPException(404, "Knjiga nije pronađena")
