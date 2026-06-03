from fastapi import FastAPI
from fastapi.responses import FileResponse
from models import User, UserAge, FeedbackSimple, Feedback

app = FastAPI()

# ──────────────────────────────────────────────
# Задание 1.1 — корневой маршрут, JSON-ответ
# ──────────────────────────────────────────────
@app.get("/")
def root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}


# ──────────────────────────────────────────────
# Задание 1.2 — возврат HTML-страницы
# ──────────────────────────────────────────────
@app.get("/html", response_class=FileResponse)
def get_html():
    return FileResponse("index.html", media_type="text/html")


# ──────────────────────────────────────────────
# Задание 1.3 — POST /calculate, сумма двух чисел
# ──────────────────────────────────────────────
from pydantic import BaseModel

class CalcInput(BaseModel):
    num1: float
    num2: float

@app.post("/calculate")
def calculate(data: CalcInput):
    return {"result": data.num1 + data.num2}


# ──────────────────────────────────────────────
# Задание 1.4 — GET /users, возвращает данные пользователя
# ──────────────────────────────────────────────
current_user = User(name="Иван Иванов", id=1)

@app.get("/users")
def get_user():
    return current_user


# ──────────────────────────────────────────────
# Задание 1.5 — POST /user, проверка совершеннолетия
# ──────────────────────────────────────────────
@app.post("/user")
def check_adult(user: UserAge):
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": user.age >= 18,
    }


# ──────────────────────────────────────────────
# Задание 2.1 — POST /feedback (базовый, без строгой валидации)
# ──────────────────────────────────────────────
feedbacks_simple: list[dict] = []

@app.post("/feedback/simple")
def submit_feedback_simple(feedback: FeedbackSimple):
    feedbacks_simple.append(feedback.model_dump())
    return {"message": f"Feedback received. Thank you, {feedback.name}."}


# ──────────────────────────────────────────────
# Задание 2.2 — POST /feedback (с валидацией и запретом слов)
# ──────────────────────────────────────────────
feedbacks: list[dict] = []

@app.post("/feedback")
def submit_feedback(feedback: Feedback):
    feedbacks.append(feedback.model_dump())
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}
