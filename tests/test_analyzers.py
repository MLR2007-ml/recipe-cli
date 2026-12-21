import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from recipecli.analyzers import Recipe
from recipecli.factories import create_slicer, create_marinator


@pytest.fixture
def recipe():
    return Recipe(["chicken", "onion"])


def test_len(recipe):
    assert len(recipe) == 2


def test_call(recipe):
    recipe(create_slicer(2))

    assert recipe.ingredients == [
        "chicken_sliced_2mm",
        "onion_sliced_2mm"
    ]


def test_str(recipe):
    result = str(recipe)

    assert "chicken" in result
    assert "onion" in result
    assert "object at" not in result


def test_history(recipe):
    recipe(create_slicer(2))
    recipe(create_marinator("soy"))

    assert recipe.history() == ["slicer", "marinator"]


def test_empty_history(recipe):
    assert recipe.history() == []


def test_ingredients_copy(recipe):
    ingredients = recipe.ingredients
    ingredients.append("carrot")

    assert recipe.ingredients == ["chicken", "onion"]