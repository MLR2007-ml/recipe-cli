"""Модуль с классом Recipe для анализа и истории операций над блюдом."""
from typing import Callable

class Recipe:
    """Хранит список ингредиентов и историю применённых к ним операций."""
    def __init__(self, ingredients: list[str]) -> None:
        self._ingredients = list(ingredients)
        self._history = []

    def __call__(self, operation: Callable[[list[str]], list[str]]) -> None:
        self._ingredients = operation(self._ingredients)
        self._history.append(operation.__name__)

    def __len__(self) -> int:
        return len(self._ingredients)

    def __str__(self) -> str:
        first_three = ", ".join(self._ingredients[:3])
        return f"Рецепт (первые 3): {first_three}"

    @property
    def ingredients(self) -> list[str]:
        """Возвращает копию текущего списка ингредиентов."""
        return list(self._ingredients) 

    def history(self) -> list[str]:
        """Возвращает список названий всех применённых операций."""
        return self._history