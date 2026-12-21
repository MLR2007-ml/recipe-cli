import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from recipecli.pipeline import CookingPipeline
from recipecli.factories import (
    create_slicer,
    create_marinator,
    create_heater,
)


@pytest.fixture
def pipeline():
    return CookingPipeline([
        create_slicer(2),
        create_marinator("soy"),
        create_heater(180)
    ])


def test_process(pipeline):
    assert pipeline.process(["chicken"]) == [
        "chicken_sliced_2mm_in_soy_heated_180C"
    ]


def test_len(pipeline):
    assert len(pipeline) == 3


def test_iter(pipeline):
    names = []

    for operation in pipeline:
        names.append(operation.__name__)

    assert names == ["slicer", "marinator", "heater"]


def test_empty_pipeline():
    pipeline = CookingPipeline([])

    assert pipeline.process(["chicken"]) == ["chicken"]


def test_empty_ingredients(pipeline):
    assert pipeline.process([]) == []


def test_original_ingredients(pipeline):
    ingredients = ["chicken", "onion"]

    pipeline.process(ingredients)

    assert ingredients == ["chicken", "onion"]