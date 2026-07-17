from __future__ import annotations

import os
from typing import Optional

from database.sqlite import connect


def apply_schema_sqlite(conn, schema_path: Optional[str] = None) -> None:
    """
    Apply schema.sql to SQLite.

    Pre-MySQL phase: schema.sql is a stub, so this function is also a stub.
    """
    if schema_path is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        schema_path = os.path.join(base_dir, "schema.sql")

    with open(schema_path, "r", encoding="utf-8") as f:
        sql = f.read()

    # Skeleton: do nothing if schema has no executable statements
    sql_stripped = sql.strip()
    if not sql_stripped or sql_stripped.startswith("--"):
        return

    conn.executescript(sql)
    conn.commit()


def migrate() -> None:
    conn = connect()
    try:
        apply_schema_sqlite(conn)
    finally:
        conn.close()
