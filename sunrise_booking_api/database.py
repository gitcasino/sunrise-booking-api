"""SQLite engine, session factory, and database initialization."""

import os
import sqlite3

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

from . import models


# Sensible local default; override with the DATABASE_PATH environment
# variable (useful for tests, which point at a temporary file).
DEFAULT_DATABASE_PATH = "sunrise_booking.db"


def get_database_path() -> str:
    """Return the database file path, overridable via DATABASE_PATH."""
    return os.environ.get("DATABASE_PATH", DEFAULT_DATABASE_PATH)


def create_app_engine(path: str | None = None):
    """Create the SQLAlchemy engine for the SQLite database."""
    db_path = path if path is not None else get_database_path()
    return create_engine(
        f"sqlite:///{db_path}",
        connect_args={"check_same_thread": False, "timeout": 30},
    )


engine = create_app_engine()


@event.listens_for(engine, "connect")
def _enable_foreign_keys(dbapi_connection, connection_record) -> None:
    """SQLite does not enforce foreign keys unless enabled per connection."""
    if isinstance(dbapi_connection, sqlite3.Connection):
        dbapi_connection.execute("PRAGMA foreign_keys = ON")


SessionLocal = sessionmaker(bind=engine)


def init_db() -> None:
    """Create all tables. Safe to call on every startup."""
    models.Base.metadata.create_all(bind=engine)
