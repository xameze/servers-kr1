from pydantic import BaseModel, Field, field_validator
import re


# Задание 1.4 — модель User с name и id
class User(BaseModel):
    name: str
    id: int


# Задание 1.5 — модель User с name и age (для проверки совершеннолетия)
class UserAge(BaseModel):
    name: str
    age: int


# Задание 2.1 — базовая модель Feedback
class FeedbackSimple(BaseModel):
    name: str
    message: str


# Задание 2.2 — модель Feedback с валидацией
FORBIDDEN_WORDS = ["кринж", "рофл", "вайб"]


class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator("message")
    @classmethod
    def check_forbidden_words(cls, v: str) -> str:
        v_lower = v.lower()
        for word in FORBIDDEN_WORDS:
            # проверяем наличие слова в любом падеже (через startswith корня)
            pattern = re.compile(re.escape(word[:4]), re.IGNORECASE)
            if pattern.search(v_lower):
                raise ValueError("Использование недопустимых слов")
        return v
