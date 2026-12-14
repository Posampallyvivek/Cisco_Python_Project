import sqlite3
from scrap_countries import countries

# create a database connection
conn = sqlite3.connect("countries.db")
cursor = conn.cursor()

# create a table for countries and country name as primary key
cursor.execute("""
CREATE TABLE IF NOT EXISTS countries (
    name TEXT PRIMARY KEY,
    capital TEXT,
    population INTEGER,
    area REAL
)
""")

# insert data into the table
cursor.executemany("INSERT INTO countries (name, capital, population, area) VALUES (?, ?, ?, ?)", countries)

# commit and close the connection
conn.commit()
conn.close()