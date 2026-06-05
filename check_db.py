import sqlite3
import pandas as pd

conn = sqlite3.connect("movies.db")

df = pd.read_sql("SELECT * FROM movies", conn)

print(df)

conn.close()