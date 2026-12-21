import sys
from pathlib import Path
import logging
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from recipecli.logger import setup_logging


@pytest.mark.parametrize("verbose, level", [
    (False, logging.INFO),
    (True, logging.DEBUG)
])
def test_logging(tmp_path, verbose, level):
    log_file = tmp_path / "app.log"
    logger = setup_logging(log_file, verbose)

    try:
        assert logger.name == "recipecli"
        assert logger.handlers[0].level == level

        logger.debug("Debug message")
        logger.info("Info message")

        content = log_file.read_text(encoding="utf-8")

        assert "Debug message" in content
        assert "Info message" in content

    finally:
        for handler in logger.handlers[:]:
            handler.close()
            logger.removeHandler(handler)

        logger.propagate = True