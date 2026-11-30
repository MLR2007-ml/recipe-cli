from typing import Callable, Iterator

class CookingPipeline:
    def __init__(self, operations: list[Callable[[list[str]], list[str]]]) -> None:
        self._operations = list(operations)

    def process(self, ingredients: list[str]) -> list[str]:
        current = list(ingredients)
        for op in self._operations:
            current = op(current)
        return current

    def __len__(self) -> int:
        return len(self._operations)

    def __iter__(self) -> Iterator[Callable[[list[str]], list[str]]]:
        return iter(self._operations)