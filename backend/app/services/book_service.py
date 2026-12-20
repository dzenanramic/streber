from __future__ import annotations

import hashlib
import logging
from datetime import UTC, datetime
from pathlib import Path

import pymupdf4llm
from llama_index.core import Document
from unstructured.partition.docx import partition_docx

from ..repository.book_repository import BookRepository

logger=logging.getLogger(__name__)
SUPPORTED={".pdf",".docx"}
def file_sha256(p: Path)->str:
    h=hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()
class BookService:
    def __init__(self, route, settings=None, embed_model=None):
        self.route=route; self.settings=settings; self.embed_model=embed_model
        self._repo=None
    @property
    def vector_repository(self):
        if self._repo is None:
            if self.embed_model is None or self.settings is None: raise RuntimeError("embed_model/settings required for indexing")
            self._repo=BookRepository(settings=self.settings, embed_model=self.embed_model)
        return self._repo
    @vector_repository.setter
    def vector_repository(self,v): self._repo=v
    def roots(self): return list(self.route) if isinstance(self.route,(list,tuple)) else [self.route]
    def list_books(self):
        return [b for r in self.roots() if Path(r).exists() for b in sorted(Path(r).iterdir()) if b.is_file()]
    def parse_books(self, books):
        docs=[]
        for b in books:
            suffix=b.suffix.lower()
            if suffix==".doc":
                logger.warning("Skipping legacy .doc (unsupported, convert to .docx): %s",b); continue
            if suffix==".pdf": text=pymupdf4llm.to_markdown(str(b))
            elif suffix==".docx":
                text="\n\n".join(str(e) for e in partition_docx(filename=str(b)))
            else: continue
            docs.append(Document(text=text, metadata={"file_name":b.name,"file_path":f"books/{b.name}","content_hash":file_sha256(b),"book_id":b.name}))
        # dedup identical text
        seen=set(); out=[]
        for d in docs:
            k=hashlib.sha256(d.text.encode()).hexdigest()
            if k not in seen: seen.add(k); out.append(d)
        return out
    def index_single_book(self, path, db=None):
        from ..models.indexed_book import IndexedBook
        path = Path(path)
        docs = self.parse_books([path])
        if not docs: return 0
        digest = file_sha256(path)
        for d in docs: d.metadata.update({"content_hash": digest, "book_id": path.name})
        from llama_index.core.node_parser import SentenceSplitter
        chunks = sum(len(SentenceSplitter(chunk_size=1024, chunk_overlap=200).get_nodes_from_documents([d])) for d in docs)
        self.vector_repository.create_index(docs)
        if db is not None:
            row = db.query(IndexedBook).filter_by(file_path=f"books/{path.name}").first() or db.query(IndexedBook).filter_by(content_hash=digest).first()
            if row: row.content_hash = digest; row.chunk_count = chunks; row.size_bytes = path.stat().st_size; row.indexed_at = datetime.now(UTC); db.commit()
        return chunks
    def index_books(self, books, db=None):
        """Skip unchanged files via IndexedBook hash table when db given."""
        from ..models.indexed_book import IndexedBook
        to_index=[]; skipped=0
        for b in books:
            if b.suffix.lower() not in SUPPORTED: continue
            digest=file_sha256(b)
            if db is not None:
                row=db.query(IndexedBook).filter_by(content_hash=digest).first()
                if row and row.indexed_at is not None: skipped+=1; continue
            to_index.append((b,digest))
        documents=self.parse_books([b for b,_ in to_index])
        if documents:
            index=self.vector_repository.create_index(documents)
            if db is not None:
                for b,digest in to_index:
                    rel=f"books/{b.name}"
                    row=db.query(IndexedBook).filter_by(file_path=rel).first() or db.query(IndexedBook).filter_by(file_name=b.name).first()
                    if row: row.file_path=rel; row.content_hash=digest; row.indexed_at=datetime.now(UTC)
                    else: db.add(IndexedBook(file_path=rel, file_name=b.name, content_hash=digest, indexed_at=datetime.now(UTC)))
                db.commit()
        else: index=None
        return index, documents, skipped

class UploadRejected(Exception):
    def __init__(self, status_code, detail): super().__init__(detail); self.status_code=status_code; self.detail=detail

async def save_uploaded_book(upload, target_dir, max_bytes, allowed=(".pdf",".docx"), db=None, subject=None, roots=()):
    """Stream an UploadFile to disk hashing as we go. Returns dict incl. duplicate flag."""
    from ..models.indexed_book import IndexedBook
    name = Path(upload.filename or "").name
    if not name: raise UploadRejected(422, "Nedostaje naziv fajla.")
    suffix = Path(name).suffix.lower()
    if suffix not in {e.lower() for e in allowed}:
        raise UploadRejected(422, f"Nedozvoljena ekstenzija '{suffix or '?'}'. Dozvoljeno: {', '.join(allowed)}.")
    target_dir = Path(target_dir); target_dir.mkdir(parents=True, exist_ok=True)
    dest = target_dir / name
    if dest.resolve().parent != target_dir.resolve(): raise UploadRejected(422, "Neispravan naziv fajla.")
    h = hashlib.sha256(); size = 0
    try:
        with dest.open("wb") as out:
            while chunk := await upload.read(1024*1024):
                size += len(chunk)
                if size > max_bytes: raise UploadRejected(413, "Fajl prevelik.")
                h.update(chunk); out.write(chunk)
    except BaseException:
        dest.unlink(missing_ok=True); raise
    if size == 0:
        dest.unlink(missing_ok=True); raise UploadRejected(422, "Prazan fajl.")
    digest = h.hexdigest()
    # Duplicate: same hash already tracked (db) or already on disk under another root/name.
    existing = None
    if db is not None:
        try:
            existing = db.query(IndexedBook).filter_by(content_hash=digest).first()
        except Exception:
            logger.exception("Dedup lookup failed"); db.rollback()
    if existing is None:
        for r in roots or [target_dir]:
            rp = Path(r)
            if not rp.exists(): continue
            for f in rp.iterdir():
                if f.is_file() and f.suffix.lower() in SUPPORTED and f.resolve() != dest.resolve() and file_sha256(f) == digest:
                    existing = f; break
            if existing: break
    if existing is not None:
        dest.unlink(missing_ok=True)
        ep = Path(existing.file_path) if hasattr(existing, "file_path") else Path(existing)
        return {"file_name": ep.name, "file_path": str(ep), "content_hash": digest, "size_bytes": size, "duplicate": True}
    if db is not None:
        try:
            row = db.query(IndexedBook).filter_by(file_path=f"books/{dest.name}").first() or IndexedBook(file_path=f"books/{dest.name}", file_name=dest.name, content_hash=digest)
            row.content_hash = digest; row.size_bytes = size; row.subject = subject
            db.add(row); db.commit(); db.refresh(row)
            rid = row.id
        except Exception:
            logger.exception("Book tracking failed"); db.rollback(); rid = None
    else:
        rid = None
    return {"file_name": dest.name, "file_path": str(dest), "content_hash": digest, "size_bytes": size, "duplicate": False, "id": rid}
