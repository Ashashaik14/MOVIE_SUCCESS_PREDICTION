import sqlite3

conn = sqlite3.connect("movies.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_name TEXT,
    genre TEXT,
    budget INTEGER,
    runtime INTEGER,
    star_power INTEGER,
    director_rating INTEGER,
    marketing_budget INTEGER,
    screens INTEGER,
    prediction TEXT,
    confidence REAL
)
""")

conn.commit()
conn.close()

print("Database created successfully!")