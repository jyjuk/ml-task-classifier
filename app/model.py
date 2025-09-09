import joblib


def load_model():
    return joblib.load("model/task_model.pkl")
