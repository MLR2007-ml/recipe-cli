import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from recipecli.factories import create_heater, create_slicer
from recipecli.pipeline import CookingPipeline


class TestCookingPipeline(unittest.TestCase):
    def test_process(self) -> None:
        ops = [create_slicer(3.0), create_heater(200)]
        pipeline = CookingPipeline(ops)
        self.assertEqual(pipeline.process(["перец"]), ["перец_sliced_3.0mm_heated_200C"])

    def test_len_and_iter(self) -> None:
        ops = [create_slicer(3.0), create_heater(200)]
        pipeline = CookingPipeline(ops)
        self.assertEqual(len(pipeline), 2)
        self.assertEqual(len(list(pipeline)), 2)


if __name__ == "__main__":
    unittest.main()