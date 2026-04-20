import sqlite3
import asyncio
from config import DB_PATH

class Database:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS complaints (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    username TEXT,
                    url TEXT,
                    reason TEXT,
                    comment TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.commit()

    async def add_complaint(self, user_id, username, url, reason, comment):
        await asyncio.to_thread(self._sync_add, user_id, username, url, reason, comment)

    def _sync_add(self, user_id, username, url, reason, comment):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "INSERT INTO complaints (user_id, username, url, reason, comment) VALUES (?, ?, ?, ?, ?)",
                (user_id, username, url, reason, comment or "Не указан")
            )
            conn.commit()

    async def get_stats(self) -> dict:
        return await asyncio.to_thread(self._sync_stats)

    def _sync_stats(self) -> dict:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT reason, COUNT(*) FROM complaints GROUP BY reason")
            return dict(cursor.fetchall())

# Глобальный экземпляр
db = Database()