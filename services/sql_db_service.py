from typing import Any, Optional, Sequence
from urllib.parse import urlparse

import pymysql
from pymysql.cursors import DictCursor


class SqlDbService:
    """Thin wrapper over direct MySQL access.

    Repositories depend on this service and inject the SQL they want to run;
    the service only knows how to open a connection and execute/read.
    """

    def __init__(self, connection_string: str):
        self._connection_string = connection_string

    def _connect(self) -> pymysql.connections.Connection:
        parsed = urlparse(self._connection_string)
        return pymysql.connect(
            host=parsed.hostname or "localhost",
            port=parsed.port or 3306,
            user=parsed.username or "root",
            password=parsed.password or "",
            database=(parsed.path or "/").lstrip("/") or None,
            cursorclass=DictCursor,
        )

    def execute_sql_query(
        self, query: str, params: Optional[Sequence[Any]] = None
    ) -> int:
        """Run an INSERT/UPDATE/DELETE (or DDL) and return affected row count."""
        conn = self._connect()
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, params or ())
                conn.commit()
                return cursor.rowcount
        finally:
            conn.close()

    def load_data_set(
        self, query: str, params: Optional[Sequence[Any]] = None
    ) -> list[dict[str, Any]]:
        """Run a SELECT and return the rows as a list of dicts."""
        conn = self._connect()
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, params or ())
                return cursor.fetchall()
        finally:
            conn.close()
