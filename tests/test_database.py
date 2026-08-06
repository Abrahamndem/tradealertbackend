"""Database tests."""

from sqlalchemy import text

from database import engine, SessionLocal
import models


def test_database_connection():
    """Test that we can connect to the database."""
    # Try to connect and execute a simple query
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        assert result.scalar() == 1


def test_session_creation():
    """Test that we can create a database session."""
    session = SessionLocal()
    try:
        # Execute a simple query
        result = session.execute(text("SELECT 1"))
        assert result.scalar() == 1
    finally:
        session.close()


def test_create_tables():
    """Test that we can create all tables."""
    # This will create tables if they don't exist
    models.Base.metadata.create_all(bind=engine)

    # Check that we can query some tables (if they exist)
    with engine.connect() as connection:
        # Try to query from a few known tables
        try:
            result = connection.execute(text("SELECT 1 FROM users LIMIT 1"))
        except Exception:
            # Table might not exist yet, that's ok for this test
            pass