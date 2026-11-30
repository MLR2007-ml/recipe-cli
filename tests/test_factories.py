import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from recipecli.factories import (
    create_heater,
    create_marinator,
    create_pipeline,
    create_slicer,
)

class TestFactories(unittest.TestCase):
    def test_slicer_and_marinator(self) -> None:
        slicer = create_slicer(2.5)
        marinator = create_marinator("soy")
        self.assertEqual(slicer(["лук"]), ["лук_sliced_2.5mm"])
        self.assertEqual(marinator(["лук"]), ["лук_in_soy"])

    def test_pipeline_and_empty_input(self) -> None:
        pipe = create_pipeline([create_slicer(5.0), create_heater(180)])
        self.assertEqual(pipe(["курица"]), ["курица_sliced_5.0mm_heated_180C"])
        self.assertEqual(pipe([]), [])


if __name__ == "__main__":
    unittest.main()