from typing import Callable

IngredientProcessor = Callable[[list[str]], list[str]]

def create_slicer(thickness: float) -> Callable[[list[str]], list[str]]: # ← передаем толщину нарезки
    def slicer(ingredients: list[str]) -> list[str]: # ← передаем ингредиенты
        result = []
        for item in ingredients:
            result.append(f"{item}_sliced_{thickness}mm")
        return result # ↑ список с толщиной каждого ингредиента 
    return slicer


def create_marinator(sauce: str) -> Callable[[list[str]], list[str]]: # маринатор
    def marinator(ingredients: list[str]) -> list[str]:
        result = []
        for item in ingredients:
            result.append(f"{item}_in_{sauce}")
        return result # ↑ маринад каждого ингредиента
    return marinator


def create_heater(temperature: int) -> Callable[[list[str]], list[str]]: # обжарка
    def heater(ingredients: list[str]) -> list[str]:
        result = []
        for item in ingredients:
            result.append(f"{item}_heated_{temperature}C")
        return result # ↑ при какой температуре
    return heater


def create_pipeline(operations: list[Callable[[list[str]], list[str]]]) -> Callable[[list[str]], list[str]]: # конвеер
    def pipeline(ingredients: list[str]) -> list[str]:
        current = ingredients
        for op in operations: # выполнение с каждом элементом 3 функции по очереди → нарезка, маринатор, обжарка
            current = op(current)
        return current
    return pipeline