import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from recipecli.factories import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline,
)


@pytest.fixture
def ingredients():
    return ["chicken", "onion"]


@pytest.mark.parametrize("thickness", [1, 2.5, 5])
def test_slicer(ingredients, thickness):
    slicer = create_slicer(thickness)

    assert slicer(ingredients) == [
        f"chicken_sliced_{thickness}mm",
        f"onion_sliced_{thickness}mm"
    ]


@pytest.mark.parametrize("sauce", ["soy", "tomato", "cream"])
def test_marinator(ingredients, sauce):
    marinator = create_marinator(sauce)

    assert marinator(ingredients) == [
        f"chicken_in_{sauce}",
        f"onion_in_{sauce}"
    ]


@pytest.mark.parametrize("temperature", [0, 180, 250])
def test_heater(ingredients, temperature):
    heater = create_heater(temperature)

    assert heater(ingredients) == [
        f"chicken_heated_{temperature}C",
        f"onion_heated_{temperature}C"
    ]


def test_empty_slicer():
    assert create_slicer(2)([]) == []


def test_empty_marinator():
    assert create_marinator("soy")([]) == []


def test_empty_heater():
    assert create_heater(180)([]) == []


def test_independent_factories():
    slicer1 = create_slicer(2)
    slicer2 = create_slicer(5)

    assert slicer1(["onion"]) == ["onion_sliced_2mm"]
    assert slicer2(["onion"]) == ["onion_sliced_5mm"]


def test_pipeline():
    pipeline = create_pipeline([
        create_slicer(2),
        create_marinator("soy"),
        create_heater(180)
    ])

    assert pipeline(["chicken"]) == [
        "chicken_sliced_2mm_in_soy_heated_180C"
    ]


def test_empty_pipeline(ingredients):
    pipeline = create_pipeline([])

    assert pipeline(ingredients) == ingredients