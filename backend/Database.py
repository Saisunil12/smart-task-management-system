
import os
import sqlite3
from pathlib import Path

from dotenv import load_dotenv

try:
    import mysql.connector
except ImportError:
    mysql = None

# Load database credentials from .env
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def _get_sqlite_connection():
    db_path = os.getenv("SQLITE_DB_PATH", str(BASE_DIR / "task_management.db"))
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT DEFAULT 'medium' CHECK(priority IN ('low', 'medium', 'high')),
            status TEXT DEFAULT 'pending' CHECK(status IN ('pending', 'completed')),
            due_date TEXT,
            category TEXT DEFAULT 'Other' CHECK(category IN ('Work', 'Personal', 'Study', 'Other'))
        )
        """
    )
    connection.commit()
    return connection


def get_db_connection():
    if mysql is not None:
        try:
            connection = mysql.connector.connect(
                host=os.getenv("DB_HOST", "localhost"),
                port=int(os.getenv("DB_PORT", "3306")),
                user=os.getenv("DB_USER", "root"),
                password=os.getenv("DB_PASSWORD"),
                database=os.getenv("DB_NAME", "task_management")
            )
            return connection
        except Exception:
            pass

    return _get_sqlite_connection()


# Test the database connection
if __name__ == "__main__":
    try:
        db = get_db_connection()
        print("Database connected successfully!")
        db.close()
    except Exception as error:
        print("Database connection failed:", error)
