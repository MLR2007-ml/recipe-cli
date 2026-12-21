import sys
from pathlib import Path
import logging
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from recipecli.decorators import log_calls, count_calls, retry


def test_log_calls(caplog):
    @log_calls
    def add(a, b):
        return a + b

    with caplog.at_level(logging.DEBUG, logger="recipecli"):
        assert add(2, 3) == 5

    assert "add" in caplog.text
    assert "Результат: 5" in caplog.text


def test_count_calls():
    @count_calls
    def hello():
        return "hello"

    hello()
    hello()
    hello()

    assert hello.call_count == 3


def test_independent_counters():
    @count_calls
    def first():
        pass

    @count_calls
    def second():
        pass

    first()
    first()
    second()

    assert first.call_count == 2
    assert second.call_count == 1


def test_retry_success():
    attempts = 0

    @retry(times=3)
    def unstable():
        nonlocal attempts
        attempts += 1

        if attempts < 3:
            raise ValueError("Error")

        return "OK"

    assert unstable() == "OK"
    assert attempts == 3


def test_retry_failure():
    @retry(times=3)
    def always_fails():
        raise ValueError("Error")

    with pytest.raises(ValueError):
        always_fails()


@pytest.mark.parametrize("decorator", [
    log_calls,
    count_calls,
    retry(times=3)
])
def test_wraps(decorator):
    @decorator
    def example():
        """Example function."""
        return 1

    assert example.__name__ == "example"
    assert example.__doc__ == "Example function."