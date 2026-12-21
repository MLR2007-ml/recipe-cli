import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from recipecli.analyzers import Recipe
from recipecli.factories import create_slicer, create_heater
from recipecli.decorators import retry


def test_empty_recipe():
    recipe = Recipe([])
    assert len(recipe) == 0


def test_single_ingredient():
    recipe = Recipe(["chicken"])
    recipe(create_slicer(2))

    assert recipe.ingredients == ["chicken_sliced_2mm"]


def test_zero_temperature():
    heater = create_heater(0)

    assert heater(["chicken"]) == ["chicken_heated_0C"]


def test_invalid_input():
    slicer = create_slicer(2)

    with pytest.raises(TypeError):
        slicer(None)


def test_retry_zero_attempts():
    @retry(times=0)
    def example():
        return "OK"

    assert example() is None