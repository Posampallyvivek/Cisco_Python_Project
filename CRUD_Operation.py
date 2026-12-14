import sqlite3
from threading import Lock
# use oops architecture for CRUD operations
class CountryDatabaseManager:
    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.lock = Lock()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS countries (
            name TEXT PRIMARY KEY,
            capital TEXT,
            population INTEGER,
            area REAL
        )
        """)
        self.conn.commit()

    def insert_country(self, name, capital, population, area):
        with self.lock:
            self.cursor.execute("INSERT INTO countries (name, capital, population, area) VALUES (?, ?, ?, ?)",
                                (name, capital, population, area))
            self.conn.commit()

    def update_country(self, name, capital=None, population=None, area=None):
        updates = []
        params = []
        if capital is not None:
            updates.append("capital = ?")
            params.append(capital)
        if population is not None:
            updates.append("population = ?")
            params.append(population)
        if area is not None:
            updates.append("area = ?")
            params.append(area)
        params.append(name)
        with self.lock:
            self.cursor.execute(f"UPDATE countries SET {', '.join(updates)} WHERE name = ?", params)
            self.conn.commit()

    def delete_country(self, name):
        with self.lock:
            self.cursor.execute("DELETE FROM countries WHERE name = ?", (name,))
            self.conn.commit()

    def fetch_all_countries(self):
        with self.lock:
            self.cursor.execute("SELECT * FROM countries")
            return self.cursor.fetchall()

    def __del__(self):
        self.conn.close()