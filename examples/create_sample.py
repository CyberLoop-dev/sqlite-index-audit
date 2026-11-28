import sqlite3
from pathlib import Path

path = Path("sample.db")
with sqlite3.connect(path) as db:
    db.executescript("""
    CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT NOT NULL);
    CREATE INDEX idx_users_email ON users(email);
    CREATE INDEX idx_users_email_copy ON users(email);
    """)
print(f"Created {path.resolve()}")
