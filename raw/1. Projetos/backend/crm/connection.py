"""PostgreSQL connection management for Spartana CRM."""
import psycopg2
import os
from contextlib import contextmanager

DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://localhost:5432/spartana')


@contextmanager
def get_connection():
    """Get PostgreSQL connection with context manager."""
    conn = psycopg2.connect(DATABASE_URL)
    try:
        yield conn
    finally:
        conn.close()


@contextmanager
def get_cursor():
    """Get PostgreSQL cursor with auto-commit on success, rollback on error."""
    with get_connection() as conn:
        cursor = conn.cursor()
        try:
            yield cursor
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise
        finally:
            cursor.close()
