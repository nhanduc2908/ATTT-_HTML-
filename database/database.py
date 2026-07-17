from __future__ import annotations

import os
import sqlite3
from dataclasses import dataclass
from typing import Any, Optional

from config import settings


@dataclass(frozen=True)
class DatabaseBackend:
    kind: str  # "sqlite" | "mysql"


class Database:
    """
    Enterprise DB facade (skeleton).

    This project is being built in phases:
    - Phase 1: SQLite fallback for local smoke-testing
    - Phase 2: MySQL implementation (later)

    IMPORTANT: MySQL code is intentionally NOT implemented yet.
    """

    def __init__(self) -> None:
        # Decide backend from env; default to sqlite.
        backend = os.getenv("DB_BACKEND", "sqlite").strip().lower()
        if backend not in {"sqlite", "mysql"}:
            backend = "sqlite"
        self._backend = DatabaseBackend(kind=backend)

    @property
    def backend(self) -> DatabaseBackend:
        return self._backend

    def get_sqlite_connection(self, db_path: Optional[str] = None) -> sqlite3.Connection:
        """
        SQLite connection for skeleton + local development.
        """
        if db_path is None:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            db_path = os.path.join(base_dir, "smart_documents.sqlite3")

        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def connect(self) -> Any:
        """
        Return a backend-specific connection/handle.
        """
        if self._backend.kind == "sqlite":
            return self.get_sqlite_connection()

        # MySQL intentionally not implemented yet (requested by user).
        raise NotImplementedError(
            "MySQL backend is planned for a later phase. Current backend=sqlite."
        )
