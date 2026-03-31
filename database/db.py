import sqlite3
import logging
from config import DB_PATH

logger = logging.getLogger(__name__)

def _connect():
    try:
        return sqlite3.connect(DB_PATH)
    except sqlite3.Error as e:
        logger.error(f"Database connection error: {e}")
        raise

def init_db():
    conn = _connect()
    try:
        cur = conn.cursor()
        cur.execute('CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY, joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)')
        conn.commit()
        logger.info("Database initialized successfully.")
    except sqlite3.Error as e:
        logger.error(f"Database initialization error: {e}")
    finally:
        conn.close()

def add_user(user_id):
    conn = _connect()
    try:
        cur = conn.cursor()
        cur.execute('INSERT OR IGNORE INTO users(user_id) VALUES(?)', (user_id,))
        conn.commit()
    except sqlite3.Error as e:
        logger.error(f"Error adding user {user_id}: {e}")
    finally:
        conn.close()

def get_user_count():
    conn = _connect()
    try:
        cur = conn.cursor()
        cur.execute('SELECT COUNT(*) FROM users')
        result = cur.fetchone()
        return int(result[0] or 0) if result else 0
    except sqlite3.Error as e:
        logger.error(f"Error getting user count: {e}")
        return 0
    finally:
        conn.close()

def get_all_users():
    conn = _connect()
    try:
        cur = conn.cursor()
        cur.execute('SELECT user_id FROM users')
        return [row[0] for row in cur.fetchall()]
    except sqlite3.Error as e:
        logger.error(f"Error getting all users: {e}")
        return []
    finally:
        conn.close()
