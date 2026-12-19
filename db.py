import mysql.connector
from config import Config


def _connect(with_db=True):
    params = dict(host=Config.DB_HOST, user=Config.DB_USER, password=Config.DB_PASSWORD)
    if with_db:
        params["database"] = Config.DB_NAME
    return mysql.connector.connect(**params)


def init_db():
    """Create the database and table if they do not exist yet."""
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
    # Parameterised query: protects against SQL injection
    cur.execute(
        "INSERT INTO messages (name, email, subject, message) VALUES (%s, %s, %s, %s)",
        (name, email, subject, message),
    )
    conn.commit()
    cur.close()
    conn.close()
