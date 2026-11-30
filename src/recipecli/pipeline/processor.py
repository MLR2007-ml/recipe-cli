from typing import Callable, Iterator

class CookingPipeline:
    def __init__(self, operations):
        self._operations = list(operations)

    def process(self, ingredients):
        current = list(ingredients)
        for op in self._operations:
            current = op(current)
        return current

    def __len__(self):
        return len(self._operations)

    def __iter__(self):
        return iter(self._operations)