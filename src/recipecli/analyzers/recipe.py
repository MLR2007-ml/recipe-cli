from typing import Callable

class Recipe:
    def __init__(self, ingredients):
        self._ingredients = list(ingredients) # список продуктов
        self._history = []

    def __call__(self, operation):
        self._ingredients = operation(self._ingredients)
        self._history.append(operation.__name__) # исполнение функции и запись ее имени

    def __len__(self):
        return len(self._ingredients) # кол-во ингредиентов

    def __str__(self):
        first_three = ", ".join(self._ingredients[:3])
        return f"Рецепт (первые 3): {first_three}"

    @property
    def ingredients(self) -> list[str]:
        return list(self._ingredients) # копия списка ингредиентов
    
    def history(self):
        return self._history # список всех операций, проделанных над блюдом