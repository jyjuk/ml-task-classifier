import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib


def train_model():
    df = pd.read_csv("data/tasks.csv")
    x = df["task_description"]
    y = df["priority"]

    model = Pipeline(
        [
            ("vectorizer", CountVectorizer()),
            ("classifier", LogisticRegression())
        ]
    )
    model.fit(x, y)
    joblib.dump(model, "model/task_model.pkl")
    print("Model trained and saved to model/task_model.pkl")


if __name__ == "__main__":
    train_model()
