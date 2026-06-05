from flask import Flask, render_template, request, redirect
import pandas as pd
import sqlite3
import pickle
import os
import json

app = Flask(__name__)

# =========================
# DATABASE + JSON FILE
# =========================
DB_NAME = "movies.db"
JSON_FILE = "movies.json"

print("Database Location:", os.path.abspath(DB_NAME))

# =========================
# LOAD MODEL
# =========================
model = pickle.load(open("movie_model.pkl", "rb"))

# =========================
# GENRE MAP
# =========================
genre_map = {
    "Action": 0,
    "Drama": 1,
    "Comedy": 2,
    "Thriller": 3,
    "Romance": 4
}

# =========================
# RESULT MAP
# =========================
result_map = {
    0: "Flop",
    1: "Average",
    2: "Hit"
}

# =========================
# CREATE TABLE
# =========================
def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS movies(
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

create_table()

# =========================
# SYNC JSON FILE
# =========================
def sync_json():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM movies", conn)
    conn.close()

    data = df.to_dict(orient="records")

    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

# =========================
# HOME
# =========================
@app.route("/")
def index():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM movies", conn)
    conn.close()

    sync_json()

    movies = df.to_dict(orient="records")
    return render_template("index.html", movies=movies)

# =========================
# ADD MOVIE
# =========================
@app.route("/add", methods=["GET", "POST"])
def add_movie():
    if request.method == "POST":

        movie_name = request.form["movie_name"]
        genre = request.form["genre"]

        budget = int(request.form["budget"])
        runtime = int(request.form["runtime"])
        star_power = int(request.form["star_power"])
        director_rating = int(request.form["director_rating"])
        marketing_budget = int(request.form["marketing_budget"])
        screens = int(request.form["screens"])

        features = [[
            genre_map[genre],
            budget,
            runtime,
            star_power,
            director_rating,
            marketing_budget,
            screens
        ]]

        pred = model.predict(features)[0]
        proba = model.predict_proba(features)[0]

        prediction = result_map[pred]
        confidence = round(max(proba) * 100, 2)

        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO movies(
            movie_name, genre, budget, runtime,
            star_power, director_rating,
            marketing_budget, screens,
            prediction, confidence
        )
        VALUES (?,?,?,?,?,?,?,?,?,?)
        """, (
            movie_name, genre, budget, runtime,
            star_power, director_rating,
            marketing_budget, screens,
            prediction, confidence
        ))

        conn.commit()
        conn.close()

        sync_json()

        return redirect("/")

    return render_template("add_movie.html")

# =========================
# DELETE MOVIE
# =========================
@app.route("/delete/<int:id>")
def delete_movie(id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM movies WHERE id=?", (id,))

    conn.commit()
    conn.close()

    sync_json()

    return redirect("/")

# =========================
# EDIT MOVIE
# =========================
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_movie(id):

    if request.method == "POST":

        movie_name = request.form["movie_name"]
        genre = request.form["genre"]

        budget = int(request.form["budget"])
        runtime = int(request.form["runtime"])
        star_power = int(request.form["star_power"])
        director_rating = int(request.form["director_rating"])
        marketing_budget = int(request.form["marketing_budget"])
        screens = int(request.form["screens"])

        features = [[
            genre_map[genre],
            budget,
            runtime,
            star_power,
            director_rating,
            marketing_budget,
            screens
        ]]

        pred = model.predict(features)[0]
        proba = model.predict_proba(features)[0]

        prediction = result_map[pred]
        confidence = round(max(proba) * 100, 2)

        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute("""
        UPDATE movies
        SET movie_name=?, genre=?, budget=?, runtime=?,
            star_power=?, director_rating=?,
            marketing_budget=?, screens=?,
            prediction=?, confidence=?
        WHERE id=?
        """, (
            movie_name, genre, budget, runtime,
            star_power, director_rating,
            marketing_budget, screens,
            prediction, confidence,
            id
        ))

        conn.commit()
        conn.close()

        sync_json()

        return redirect("/")

    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query(f"SELECT * FROM movies WHERE id={id}", conn)
    conn.close()

    movie = df.iloc[0].to_dict()

    return render_template("edit_movie.html", movie=movie)

# =========================
# RUN APP
# =========================
if __name__ == "__main__":
    app.run(debug=True)