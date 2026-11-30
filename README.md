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

```text
recipe-cli/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── data/
│   └── input.txt
├── examples/
│   └── demo_usage.sh
├── src/
│   └── recipecli/
│       ├── __init__.py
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
    └── test_pipeline.py