import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier

# Load dataset
df = pd.read_csv("movies.csv")

# Convert Genre to Numeric
genre_map = {
    "Action": 0,
    "Drama": 1,
    "Comedy": 2,
    "Thriller": 3,
    "Romance": 4
}

df["genre"] = df["genre"].map(genre_map)

# Convert Prediction Labels
prediction_map = {
    "Flop": 0,
    "Average": 1,
    "Hit": 2
}

df["prediction"] = df["prediction"].map(prediction_map)

# Features
X = df[
    [
        "genre",
        "budget",
        "runtime",
        "star_power",
        "director_rating",
        "marketing_budget",
        "screens"
    ]
]

# Target
y = df["prediction"]

# Train Model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X, y)

# Save Model
pickle.dump(model, open("movie_model.pkl", "wb"))

print("\n✅ Model Trained Successfully!")
print("✅ movie_model.pkl created")