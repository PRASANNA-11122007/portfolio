import os
import sqlite3

from config import Config

# DB_TYPE=mysql (default, used locally with WAMP) or DB_TYPE=sqlite (free hosting without MySQL)
DB_TYPE = os.getenv("DB_TYPE", "mysql").lower()
SQLITE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "portfolio.db")

if DB_TYPE == "mysql":
    import mysql.connector


def _connect(with_db=True):
    if DB_TYPE == "sqlite":
        return sqlite3.connect(SQLITE_PATH)
    params = dict(host=Config.DB_HOST, user=Config.DB_USER, password=Config.DB_PASSWORD)
    if with_db:
        params["database"] = Config.DB_NAME
    return mysql.connector.connect(**params)


def init_db():
    """Create the database and table if they do not exist yet."""
    if DB_TYPE == "sqlite":
        conn = _connect()
        conn.execute(
            """CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                subject TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )"""
        )
        conn.commit()
        conn.close()
        return

    conn = _connect(with_db=False)
    cur = conn.cursor()
    cur.execute(f"CREATE DATABASE IF NOT EXISTS `{Config.DB_NAME}` CHARACTER SET utf8mb4")
    cur.execute(f"USE `{Config.DB_NAME}`")
    cur.execute(
        """CREATE TABLE IF NOT EXISTS messages (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(150) NOT NULL,
            subject VARCHAR(150) NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) CHARACTER SET utf8mb4"""
    )
    conn.commit()
    cur.close()
    conn.close()


def save_message(name, email, subject, message):
    conn = _connect()
    cur = conn.cursor()
    marker = "?" if DB_TYPE == "sqlite" else "%s"
    # Parameterised query: protects against SQL injection
    cur.execute(
        f"INSERT INTO messages (name, email, subject, message) VALUES ({marker}, {marker}, {marker}, {marker})",
        (name, email, subject, message),
    )
    conn.commit()
    cur.close()
    conn.close()
