from typing import Callable

IngredientProcessor = Callable[[list[str]], list[str]]

def create_slicer(thickness: float): # ← передаем толщину нарезки
    def slicer(ingredients): # ← передаем ингредиенты
        result = []
        for item in ingredients:
            result.append(f"{item}_sliced_{thickness}mm")
        return result # ↑ список с толщиной каждого ингредиента 
    return slicer


def create_marinator(sauce: str): # маринатор
    def marinator(ingredients):
        result = []
        for item in ingredients:
            result.append(f"{item}_in_{sauce}")
        return result # ↑ маринад каждого ингредиента
    return marinator


def create_heater(temperature: int): # обжарка
    def heater(ingredients):
        result = []
        for item in ingredients:
            result.append(f"{item}_heated_{temperature}C")
        return result # ↑ при какой температуре
    return heater


def create_pipeline(operations): # конвеер
    def pipeline(ingredients):
        current = ingredients
        for op in operations: # выполнение с каждом элементом 3 функции по очереди → нарезка, маринатор, обжарка
            current = op(current)
        return current
    return pipeline