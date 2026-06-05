import pandas as pd
import sqlite3

df = pd.read_csv("movies.csv")

conn = sqlite3.connect("movies.db")

df.to_sql(
    "movies",
    conn,
    if_exists="append",
    index=False
)

conn.close()

print("CSV Data Imported")