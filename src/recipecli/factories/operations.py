"""Модуль с фабриками замыканий для поэтапной обработки ингредиентов."""
from typing import Callable

IngredientProcessor = Callable[[list[str]], list[str]]

def create_slicer(thickness: float) -> Callable[[list[str]], list[str]]:
    """Создаёт функцию нарезки ингредиентов с заданной толщиной в миллиметрах."""
    def slicer(ingredients: list[str]) -> list[str]:
        result = []
        for item in ingredients:
            result.append(f"{item}_sliced_{thickness}mm")
        return result 
    return slicer


def create_marinator(sauce: str) -> Callable[[list[str]], list[str]]:
    """Создаёт функцию маринования ингредиентов в указанном соусе."""
    def marinator(ingredients: list[str]) -> list[str]:
        result = []
        for item in ingredients:
            result.append(f"{item}_in_{sauce}")
        return result 
    return marinator


def create_heater(temperature: int) -> Callable[[list[str]], list[str]]:
    """Создаёт функцию термической обработки ингредиентов при заданной температуре."""
    def heater(ingredients: list[str]) -> list[str]:
        result = []
        for item in ingredients:
            result.append(f"{item}_heated_{temperature}C")
        return result
    return heater


def create_pipeline(operations: list[Callable[[list[str]], list[str]]]) -> Callable[[list[str]], list[str]]:
    """Объединяет список операций в единую последовательную функцию обработки."""
    def pipeline(ingredients: list[str]) -> list[str]:
        current = ingredients
        for op in operations:
            current = op(current)
        return current
    return pipeline