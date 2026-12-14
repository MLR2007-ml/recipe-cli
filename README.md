# recipe-cli

Консольная утилита для последовательной кулинарной обработки и анализа списка ингредиентов, разработанная на базе модульного пакета `recipecli`.

Репозиторий: `https://github.com/MLR2007-ml/recipe-cli`

## Вариант и предметная область

* **Вариант ЛР № 8:** Вариант 9 (`Closure_3` — «Кулинарный конвейер / Recipe Processor»)
* **Предметная область:** Ингредиенты и рецепты (нарезка, маринование, термическая обработка)
* **Тип входных данных:** `list[str]` (список названий продуктов)

## Обоснование формата входных данных

Выбран формат `.txt` (по одному ингредиенту на строку), так как входные данные представляют собой плоский список текстовых строк без вложенных полей и метаданных.

## Структура проекта

    recipe-cli/
    ├── README.md
    ├── REPORT_DEBUGGING.md
    ├── REPORT_PROFILING.md
    ├── LICENSE
    ├── requirements.txt
    ├── .gitignore
    ├── main.py
    ├── benchmark.py
    ├── profile_lines.py
    ├── data/
    │   └── input.txt
    ├── debugging/
    │   ├── __init__.py
    │   └── closure_3.py
    ├── examples/
    │   └── demo_usage.sh
    ├── src/
    │   └── recipecli/
    │       ├── __init__.py
    │       ├── logger.py
    │       ├── factories/
    │       │   ├── __init__.py
    │       │   └── operations.py
    │       ├── decorators/
    │       │   ├── __init__.py
    │       │   └── tools.py
    │       ├── analyzers/
    │       │   ├── __init__.py
    │       │   └── recipe.py
    │       └── pipeline/
    │           ├── __init__.py
    │           └── processor.py
    └── tests/
        ├── __init__.py
        ├── test_factories.py
        ├── test_decorators.py
        ├── test_analyzers.py
        ├── test_pipeline.py
        └── test_debugging.py

## Установка и требования

* Требуется **Python 3.10+**.
* Основная программа использует стандартную библиотеку Python.
* Для дополнительного построчного профилирования используется line_profiler.
* Клонирование репозитория и переход в директорию проекта:

    ```bash
    git clone https://github.com/MLR2007-ml/recipe-cli.git
    cd recipe-cli
    ```
* Установка зависимости для профилирования:

    python -m pip install -r requirements.txt

## Примеры запуска

    # 1. Вывод справки
    python main.py --help

    # 2. Обработка конвейером с нарезкой, маринадом, обжаркой и подробным выводом
    python main.py -i data/input.txt -o data/output.txt --slice-thickness 2.5 --marinade teriyaki --heat-temp 180 -v

    # 3. Анализ рецепта с выводом истории операций
    python main.py -i data/input.txt --mode analyze --slice-thickness 5.0 --marinade soy

    # 4. Сводная статистика по ингредиентам
    python main.py -i data/input.txt --mode stats

## Формат входного файла

Входной файл `data/input.txt` содержит по одному ингредиенту на строку в кодировке UTF-8:

    курица
    перец
    лук
    чеснок
    морковь

## Таблица аргументов CLI

| Аргумент | Короткий | Тип | Обязательный | По умолчанию | Описание |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `--input` | `-i` | `str` | Да | — | Путь к входному `.txt` файлу со списком ингредиентов |
| `--output` | `-o` | `str` | Нет | `data/output.txt` | Путь к выходному файлу (для режима `process`) |
| `--mode` | `-m` | `str` | Нет | `process` | Режим работы: `process`, `analyze` или `stats` |
| `--verbose` | `-v` | флаг | Нет | `False` | Включает вывод DEBUG-сообщений в консоль |
| `--slice-thickness` | — | `float` | Нет | `None` | Толщина нарезки ингредиентов в миллиметрах |
| `--marinade` | — | `str` | Нет | `None` | Название соуса для маринования |
| `--heat-temp` | — | `int` | Нет | `None` | Температура обжарки в градусах Цельсия |

### Показатели режима `stats`

1. Общее количество ингредиентов в файле.
2. Количество уникальных ингредиентов.
3. Самый короткий ингредиент по числу символов.
4. Самый длинный ингредиент по числу символов.

## Запуск тестов

    python -m unittest discover tests -v

## Отчёт по проверке

### Негативные сценарии и коды выхода

| Сценарий | Команда | Код выхода |
| :--- | :--- | :---: |
| Успешный запуск | `python main.py -i data/input.txt --slice-thickness 2.5` | `0` |
| Файл не существует | `python main.py -i data/missing.txt` | `1` |
| Указана папка вместо файла | `python main.py -i data/` | `1` |
| Пустой входной файл | `python main.py -i data/empty.txt` (предупреждение) | `0` |
| Битая кодировка файла | `python main.py -i data/broken.txt` | `3` |

### Пример журнала `data/app.log`

    [2026-11-30 21:05:12] [INFO] Запуск утилиты v1.0.0
    [2026-11-30 21:05:12] [INFO] Аргументы: input=data/input.txt, output=data/output.txt, mode=process
    [2026-11-30 21:05:12] [INFO] Загружен файл data\input.txt (5 строк)
    [2026-11-30 21:05:12] [INFO] Операция slicer: элементов 5
    [2026-11-30 21:05:12] [INFO] Операция marinator: элементов 5
    [2026-11-30 21:05:12] [INFO] Сохранено в data\output.txt (5 строк)
    [2026-11-30 21:05:12] [INFO] Завершение работы

## Логирование

В лабораторной работе №11 вывод через print() заменён на стандартный модуль logging.

Настройка логирования выполняется в файле `src/recipecli/logger.py` с помощью функции `setup_logging()`.

Используемые уровни логирования:

| Уровень | Назначение |
|---|---|
| DEBUG | Аргументы функций, результаты и этапы обработки |
| INFO | Основная информация о работе программы |
| WARNING | Предупреждения |
| ERROR | Ошибки выполнения программы |

Без флага `--verbose` в консоли отображаются сообщения INFO и выше. При использовании `--verbose` дополнительно отображаются DEBUG-сообщения.

Запуск без подробного вывода:

    python main.py -i data/input.txt --slice-thickness 2.5

Запуск с подробным выводом:

    python main.py -i data/input.txt --slice-thickness 2.5 -v

Все сообщения записываются в файл `data/app.log` в режиме дозаписи.

Для настройки логирования используется `dictConfig()`. Также реализована автоматическая ротация логов через `RotatingFileHandler`: максимальный размер файла составляет 1 МиБ, сохраняются три резервные копии.

## Отладка

В предоставленном скрипте варианта Closure_3 найдены и исправлены семь ошибок.

Для поиска ошибок использовался отладчик Visual Studio Code.

Порядок запуска отладчика:

1. Открыть файл `debugging/closure_3.py`.
2. Установить точку останова клавишей F9.
3. Запустить отладку клавишей F5.
4. Выполнять код пошагово клавишами F10 и F11.
5. Просматривать значения переменных в Variables и Debug Console.

Запуск исправленного скрипта:

    python debugging/closure_3.py

Проверка исправленных ошибок через автотесты:

    python -m unittest tests.test_debugging -v

Всего в проекте 15 успешно пройденных автотестов.

Подробные результаты: [REPORT_DEBUGGING.md](REPORT_DEBUGGING.md).

## Профилирование

Для измерения производительности использовались cProfile, timeit и line_profiler.

Профилирование через cProfile:

    python -m cProfile -s cumulative main.py -i data/input.txt --mode process --slice-thickness 2.5 --marinade soy --heat-temp 180

Профилирование через timeit:

    python benchmark.py

Построчное профилирование через line_profiler:

    python -m pip install line_profiler
    python profile_lines.py

Результаты измерений:

| Режим | Время выполнения |
|---|---:|
| process | 0.081 сек. |
| analyze | 0.079 сек. |
| stats | 0.078 сек. |

Подробные результаты и рекомендации по оптимизации представлены в файле [REPORT_PROFILING.md](REPORT_PROFILING.md).

## Автор

Михайлов Лев Романович, группа ИТ-7
