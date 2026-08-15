from sqlalchemy import text

from vector_store import get_engine


def test_connection():
    engine = get_engine()

    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT 1")
        )

        print("Database Connected!")
        print("Result:", result.scalar())


if __name__ == "__main__":
    test_connection()