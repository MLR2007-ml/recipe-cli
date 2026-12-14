import logging
from logging.config import dictConfig # настраивает логирование по словарю
from pathlib import Path


def setup_logging(log_file, verbose=False): # создает логгер с указанным файлом и уровнем логирования
    log_file = Path(log_file)
    log_file.parent.mkdir(parents=True, exist_ok=True)

    if verbose:
        console_level = "DEBUG"
    else:
        console_level = "INFO"

    config = {
        "version": 1,

        "disable_existing_loggers": False,

        "formatters": {
            "standard": {
                "format": "[%(asctime)s] [%(levelname)s] %(message)s",
                "datefmt": "%Y-%m-%d %H:%M:%S"
            }
        },

        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "level": console_level,
                "formatter": "standard"
            },

            "file": {
                "class": "logging.handlers.RotatingFileHandler",
                "level": "DEBUG",
                "formatter": "standard",
                "filename": str(log_file),
                "encoding": "utf-8",
                "mode": "a",
                "maxBytes": 1048576, # максимальный размер файла
                "backupCount": 3 # количество резервных копий
            }
        },

        "loggers": {
            "recipecli": {
                "level": "DEBUG",
                "handlers": ["console", "file"],
                "propagate": False
            }
        }
    }

    dictConfig(config)

    return logging.getLogger("recipecli")