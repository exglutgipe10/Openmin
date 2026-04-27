"""Verify PostgreSQL schema and view creation."""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))


def verify_schema():
    """Verify schema created tables and view works."""
    try:
        from crm.connection import get_cursor
    except Exception as e:
        print(f"Connection failed: {e}")
        return False

    try:
        with get_cursor() as cur:
            # Check tables exist
            cur.execute(
                """SELECT table_name FROM information_schema.tables
                   WHERE table_schema = 'public'
                   AND table_name IN ('envios', 'followups')"""
            )
            tables = [row[0] for row in cur.fetchall()]
            assert 'envios' in tables, "Table envios not created"
            assert 'followups' in tables, "Table followups not created"
            print(f"Tables OK: {tables}")

            # Check view works
            cur.execute("SELECT 1 FROM funil LIMIT 1")
            print("Funil view OK")

        print("Schema verification PASSED")
        return True
    except Exception as e:
        print(f"Schema verification FAILED: {e}")
        return False


if __name__ == "__main__":
    verify_schema()
