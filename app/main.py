from fastapi import FastAPI
from pydantic import BaseModel
from app.model import load_model

app = FastAPI()
model = load_model()


class TaskInput(BaseModel):
    task_description: str


@app.post("/predict")
def predict_priority(task: TaskInput):
    prediction = model.predict([task.task_description])[0]
    return {"predicted_priority": prediction}
