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

    