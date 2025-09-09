# ML Task Classifier API

Мікросервіс для класифікації задач за пріоритетом (`high` / `low`) на основі текстового опису.  
Навчання моделі та інтеграція з FastAPI для REST API.

---

## Швидкий старт

### Вимоги

- Python 3.12+
- pip
- virtualenv (опціонально)

### Встановлення

```bash
git clone https://github.com/jyjuk/ml_task_classifier.git
cd ml_task_classifier
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Структура
    ml_task_classifier/
    ├── app/
    │   ├── main.py          # FastAPI API
    │   ├── model.py         # Завантаження моделі
    │   ├── train.py         # Навчання моделі
    ├── data/
    │   └── tasks.csv        # Вхідні дані
    ├── model/
    │   └── task_model.pkl   # Збережена модель
    ├── requirements.txt
    ├── .gitignore

## API
    POST /predict
    Приймає опис задачі та повертає прогнозований пріоритет:
```bash
{
  "task_description": "Fix login bug on website"
}
```
    Відповідь:
```bash
{
  "predicted_priority": "high"
}
```
## Swagger UI: http://localhost:8000/docs

    Навчання моделі
```bash
python app/train.py
```
    Модель буде збережена у model/task_model.pkl