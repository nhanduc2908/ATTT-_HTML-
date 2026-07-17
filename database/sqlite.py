from __future__ import annotations

import os
import sqlite3
from typing import Optional


def connect(db_path: Optional[str] = None) -> sqlite3.Connection:
    """
    SQLite connection helper for local/dev smoke testing (pre-MySQL phase).
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    if db_path is None:
        db_path = os.path.join(base_dir, "smart_documents.sqlite3")

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn
