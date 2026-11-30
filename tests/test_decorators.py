import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from recipecli.decorators import count_calls, log_calls, retry


class TestDecorators(unittest.TestCase):
    def test_count_calls(self) -> None:
        @count_calls
        def sample(x: int) -> int:
            return x + 1

        sample(1)
        sample(2)
        self.assertEqual(sample.call_count, 2)  # type: ignore[attr-defined]

    def test_retry_and_log_metadata(self) -> None:
        attempts = 0

        @log_calls
        @retry(times=3)
        def unstable() -> str:
            nonlocal attempts
            attempts += 1
            if attempts < 2:
                raise ValueError("fail")
            return "ok"

        self.assertEqual(unstable(), "ok")
        self.assertEqual(unstable.__name__, "unstable")


if __name__ == "__main__":
    unittest.main()