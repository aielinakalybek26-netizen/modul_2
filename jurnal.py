"""Проект 1. Электронный журнал."""
import json
from abc import ABC, abstractmethod
from pathlib import Path

DATA_FILE = Path(__file__).with_mame("jurnal.json")


class Work(ABC):
    """Абстрактная работа студента."""

    def __init__(self, student, title, score):
        self.student = student
        self.title = title
        self.score = score #Проверка выполняется в сеттере

    @property
    def score(self):
        return self.__score
    @score.setter
    def score(self, value):
        if not 0<= value <= 100:
            raise ValueError("Балл должен быть от 0 до 100")
        self.__score = value

    @abstractmethod
    def final_score(self):
        """Итоговый балл: у каждого наследника свое правило."""

    def to_dict(self):
        return {
            "type": type(self).__name__,
            "student": self.student,
            "title": self.title,
            "score": self.score
        }
    def __str__(self):
        return (F"{self.student} | {self.title} | балл: {self.score:g} | "
                f"итог: {self.final_score():g}")

class Test(Work):
    def __init__(self, student, title, score):
        super().__init__(student, title, score)

    def final_score(self):
        return self.score

    def __str__(self):
        return f"[Тест] {super().__str__()}"

class Homework(Work):
    def __init__(self, student, title, score, days_late):
        super().__init__(student, title, score)
        if days_late < 0:
            raise ValueError("Дни опоздания не могут быть отрицательными")  
        self.days_late = days_late

    def final_score(self):
        #минут 10% от балла каждый день, но не меньше 0
        return max(0, self.score * (10 -self.days_late) / 10)

    def to_dict(self): 
        return {**super().to_dict(), "days_late": self.days_late}

    def __str__(self):
        return f"[Домашка] {super().__str__()} | опоздание: {self.days_late} дн."

class Project(Work):
    def __init__(self, student, title, score, on_time):
        super().__init__(student, title, score)
        self.on_time = on_time

    def final_score(self):
        bonus = 10 if self.on_time else 0
        return min(100, self.score + bonus)

    def to_dict(self):
        return{**super().to_dict(), "on_time": self.on_time}

    def __str__(self):
        status = "вовремя" if self.on_time else "с опозданим"
        return f"[Проект] {super().__str__()} | сдан {status}"

CLASSES = {"Test": Test, "Homework": Homework, "Project": Project}
    def input_text(prompt):
        while True:
            text = input(prompt).strip()
            if text:
                return text
            print("Поле не может быть пустым.")

    def input_score():
        while True:
            try:
                value = float(input("Балл (0-100):").replace(",", "."))
                if 0 <= value <= 100:
                    return value
                print("Балл должен быть от 0 до 100")
            except ValueError:
                print("Пожалуйста, введите число.")

    def input_days():
        while True:
            try:
                days = int(input("Дней опоздания:"))
            except ValueError:
                print("Пожалуйста, введите целое число.")
                continue
            if days >= 0:
                return days
            print("Дни опоздания не могут быть отрицательнымию")

    
