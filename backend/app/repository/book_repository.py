import hashlib
import uuid

from llama_index.core import Document, StorageContext, VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter
from llama_index.vector_stores.postgres import PGVectorStore
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from ..config import Settings
from ..database import engine

EMBED_MODEL = "text-embedding-3-small"
CHUNK_SIZE = 1024


def deterministic_node_id(content_hash: str, embed_model: str, chunk_text: str) -> str:
    """UUIDv5 from content only — identical for legacy rows and fresh parses, no chunk_idx."""
    text_hash = hashlib.sha256(chunk_text.encode("utf-8")).hexdigest()
    return str(uuid.uuid5(uuid.NAMESPACE_URL, f"{content_hash}:{embed_model}:{text_hash}"))


class BookRepository:
    def __init__(self, settings: Settings, embed_model):
        self.settings = settings
        self.embed_model = embed_model

    @property
    def physical_table(self) -> str:
        # llama-index PGVectorStore stores rows in "data_<table_name>".
        return f"data_{self.settings.book_table_name}"

    def _get_vector_store(self):
        # PGVectorStore.from_params only derives the async connection string
        # (host/port kwargs) when none is passed, yielding "...@None:None/...".
        # Always pass an explicit asyncpg URL derived from the resolved one.
        from sqlalchemy.engine import make_url

        url = make_url(self.settings.resolved_database_url)
        query = dict(url.query)
        query.pop("channel_binding", None)  # asyncpg does not accept it
        if "sslmode" in query:
            query["ssl"] = query.pop("sslmode")
        async_url = url.set(drivername="postgresql+asyncpg", query=query)
        return PGVectorStore.from_params(
            connection_string=self.settings.resolved_database_url,
            async_connection_string=str(async_url),
            table_name=self.settings.book_table_name,
            embed_dim=self.settings.embedding_dim,
        )

    def _existing_node_ids(self, node_ids: list[str]) -> set[str]:
        if not node_ids:
            return set()
        try:
            with engine.connect() as conn:
                rows = conn.execute(
                    text(f'SELECT node_id FROM "{self.physical_table}" WHERE node_id = ANY(:ids)'),
                    {"ids": node_ids},
                ).fetchall()
            return {r[0] for r in rows}
        except SQLAlchemyError:
            return set()  # table may not exist yet on a fresh DB

    def create_index(self, documents: list[Document]) -> VectorStoreIndex:
        splitter = SentenceSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=200)
        fresh_nodes = []
        for doc in documents:
            meta = doc.metadata or {}
            content_hash = meta.get("content_hash", "")
            nodes = splitter.get_nodes_from_documents([doc])
            for node in nodes:
                node.id_ = deterministic_node_id(content_hash, EMBED_MODEL, node.get_content())
                node.metadata.update({
                    "content_hash": content_hash,
                    "embedding_model": EMBED_MODEL,
                    "chunk_size": CHUNK_SIZE,
                    "file_path": meta.get("file_path", f"books/{meta.get('file_name', '')}"),
                })
            existing = self._existing_node_ids([n.id_ for n in nodes])
            fresh_nodes.extend(n for n in nodes if n.id_ not in existing)
        vector_store = self._get_vector_store()
        storage_context = StorageContext.from_defaults(vector_store=vector_store)
        index = VectorStoreIndex(nodes=[], storage_context=storage_context, embed_model=self.embed_model)
        if fresh_nodes:
            index.insert_nodes(fresh_nodes)
        return index

    def delete_vectors_by_hash(self, content_hash: str) -> int:
        """Delete chunks whose metadata content_hash matches exactly."""
        with engine.begin() as conn:
            result = conn.execute(
                text(f"""DELETE FROM "{self.physical_table}" WHERE metadata_->>'content_hash' = :h"""),
                {"h": content_hash},
            )
            return result.rowcount or 0
