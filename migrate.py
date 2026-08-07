import sys
from sqlalchemy import text
from database import engine

def migrate():
    with engine.begin() as conn:
        try:
            conn.execute(text("ALTER TABLE users ADD COLUMN push_enabled BOOLEAN DEFAULT true;"))
            conn.execute(text("ALTER TABLE users ADD COLUMN signals_enabled BOOLEAN DEFAULT true;"))
            conn.execute(text("ALTER TABLE users ADD COLUMN price_alerts_enabled BOOLEAN DEFAULT false;"))
            print("Successfully added notification columns to Postgres.")
        except Exception as e:
            print(f"Migration failed or columns already exist: {e}")

if __name__ == "__main__":
    migrate()
