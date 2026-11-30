import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from recipecli.analyzers import Recipe
from recipecli.factories import create_marinator, create_slicer


class TestRecipe(unittest.TestCase):
    def test_call_and_history(self) -> None:
        dish = Recipe(["говядина", "лук"])
        dish(create_slicer(10.0))
        dish(create_marinator("garlic"))
        self.assertEqual(dish.ingredients, ["говядина_sliced_10.0mm_in_garlic", "лук_sliced_10.0mm_in_garlic"])
        self.assertEqual(dish.history(), ["slicer", "marinator"])

    def test_len_and_str(self) -> None:
        dish = Recipe(["а", "б", "в", "г"])
        self.assertEqual(len(dish), 4)
        self.assertEqual(str(dish), "Рецепт (первые 3): а, б, в")


if __name__ == "__main__":
    unittest.main()