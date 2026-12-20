import os
import sys
from logging.config import fileConfig
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from alembic import context
from sqlalchemy import engine_from_config, text

config = context.config
if config.config_file_name:
    fileConfig(config.config_file_name, disable_existing_loggers=False)

from app.database import DATABASE_URL as APP_DATABASE_URL  # noqa: E402
from app.database import Base  # noqa: E402
from app.models import flash_cards_model, indexed_book, review_log  # noqa: E402,F401

url = os.environ.get("DATABASE_URL") or APP_DATABASE_URL or config.get_main_option("sqlalchemy.url")
target_metadata = Base.metadata
LOCK_KEY = 727272


def run_migrations_offline():
    context.configure(url=url, target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    cfg = dict(config.get_section(config.config_ini_section, {}))
    if url:
        cfg["sqlalchemy.url"] = url
    connectable = engine_from_config(cfg, prefix="sqlalchemy.")
    with connectable.connect() as connection:
        # Advisory lock on this same connection: two devices booting at once
        # must not race the migrations.
        connection.execute(text("SELECT pg_advisory_lock(:k)"), {"k": LOCK_KEY})
        connection.commit()
        try:
            context.configure(connection=connection, target_metadata=target_metadata)
            with context.begin_transaction():
                context.run_migrations()
        finally:
            connection.execute(text("SELECT pg_advisory_unlock(:k)"), {"k": LOCK_KEY})
            connection.commit()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
