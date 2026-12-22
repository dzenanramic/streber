from functools import lru_cache
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent
LOCAL_HOSTS = {"localhost", "127.0.0.1", "db", "postgres"}


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env", env_file_encoding="utf-8", extra="ignore"
    )
    deepseek_api_key: str = ""
    typesafe_api_key: str = ""
    open_api_key: str = ""
    postgres_user: str = "postgres"
    postgres_password: str = ""
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "streber"
    database_url: str = ""
    postgres_sslmode: str = "disable"

    book_table_name: str = "book_embeddings"
    embedding_dim: int = 1536

    typesafe_api_url: str = "https://api.typesafe.ai"
    typesafe_model: str = "jev-latest"
    whisper_model: str = "medium"
    whisper_language: str = "bs"
    max_audio_bytes: int = 25 * 1024 * 1024
    max_book_bytes: int = 50 * 1024 * 1024
    max_upload_bytes: int = 50 * 1024 * 1024
    allowed_book_extensions: tuple[str, ...] = (".pdf", ".docx")
    fsrs_desired_retention: float = 0.9
    new_cards_per_day: int = 15
    timezone: str = "Europe/Sarajevo"

    # Served by the backend itself, so the browser needs no cross-origin access.
    frontend_dir: str = str(BASE_DIR.parent / "frontend")
    allowed_hosts: tuple[str, ...] = ("localhost", "127.0.0.1", "testserver")

    # Card generation and translation.
    card_model: str = "deepseek-flash"
    translator: str = "deepseek"  # deepseek | muse | local
    muse_base_url: str = ""
    muse_model: str = ""
    muse_api_key: str = ""
    local_base_url: str = "http://localhost:11434/v1"
    local_model: str = "qwen3:4b"

    enable_mcp: bool = True
    mcp_host: str = "127.0.0.1"
    mcp_path: str = "/mcp"

    @property
    def resolved_database_url(self) -> str:
        """Single source of truth for the DB URL (Neon DATABASE_URL or local POSTGRES_*)."""
        if self.database_url:
            url = self.database_url.strip()
            for scheme in ("postgres://", "postgresql://"):
                if url.startswith(scheme):
                    url = "postgresql+psycopg://" + url[len(scheme):]
                    break
            parts = urlsplit(url)
            query = dict(parse_qsl(parts.query))
            # Neon URLs often omit the port; llama-index PGVectorStore then
            # builds an async URL with port "None" and SQLAlchemy raises
            # ValueError: invalid literal for int(): 'None'. Default to 5432.
            if parts.port is None and parts.hostname:
                netloc = parts.netloc
                userinfo = ""
                if "@" in netloc:
                    userinfo, netloc = netloc.rsplit("@", 1)
                    userinfo += "@"
                host = parts.hostname
                if ":" in host and not host.startswith("["):
                    host = f"[{host}]"
                parts = parts._replace(netloc=f"{userinfo}{host}:5432")
            if "sslmode" not in query and (parts.hostname or "") not in LOCAL_HOSTS:
                query["sslmode"] = "require"
                url = urlunsplit(parts._replace(query=urlencode(query)))
            else:
                url = urlunsplit(parts)
            return url
        url = (
            f"postgresql+psycopg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )
        if self.postgres_sslmode and self.postgres_sslmode != "disable":
            url += f"?sslmode={self.postgres_sslmode}"
        return url


@lru_cache
def get_settings() -> Settings:
    return Settings()
