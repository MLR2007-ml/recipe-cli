import logging
from pathlib import Path


def setup_logging(log_file, verbose=False): # создает логгер
    logger = logging.getLogger("recipecli")
    logger.setLevel(logging.DEBUG)

    formatter = logging.Formatter( # задает формат сообщений
        "[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    console = logging.StreamHandler() # отвечает за вывод в консоль

    if verbose: # подробный вывод
        console.setLevel(logging.DEBUG)
    else:
        console.setLevel(logging.INFO)

    console.setFormatter(formatter)

    log_file = Path(log_file)
    log_file.parent.mkdir(parents=True, exist_ok=True)

    file = logging.FileHandler(log_file, mode="a", encoding="utf-8") # отвечает за вывод в файл
    file.setLevel(logging.DEBUG) # ↑ "mode='a'" сохраняет предыдущие записи в файле
    file.setFormatter(formatter)

    logger.addHandler(console) # добавляет обработчик консоли к логгеру
    logger.addHandler(file) # добавляет обработчик файла к логгеру

    return logger