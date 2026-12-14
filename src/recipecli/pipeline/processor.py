"""Модуль с классом CookingPipeline для последовательной конвейерной обработки."""

from typing import Callable, Iterator
import logging

logger = logging.getLogger("recipecli")

class CookingPipeline:
    """Управляет очередью кулинарных операций и применяет их к списку ингредиентов."""
    def __init__(self, operations: list[Callable[[list[str]], list[str]]]) -> None:
        self._operations = list(operations)

    def process(self, ingredients: list[str]) -> list[str]:
        """Последовательно применяет все операции конвейера к копии списка ингредиентов."""
        current = list(ingredients)

        for op in self._operations:
            current = op(current)
            logger.debug(f"Операция {op.__name__}: ингредиентов {len(current)}")

        return current

    def __len__(self) -> int:
        return len(self._operations)

    def __iter__(self) -> Iterator[Callable[[list[str]], list[str]]]:
        return iter(self._operations)