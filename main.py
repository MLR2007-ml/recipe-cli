import argparse
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from recipecli import CookingPipeline, Recipe, __version__
from recipecli.decorators import log_calls
from recipecli.factories import create_heater, create_marinator, create_slicer

def write_log(level: str, text: str) -> None:
    log_path = Path("data/app.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)
    time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with log_path.open("a", encoding="utf-8") as f:
        f.write(f"[{time_str}] [{level}] {text}\n")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Кулинарный конвейер ингредиентов")
    parser.add_argument("-i", "--input", required=True, help="Входной .txt файл")
    parser.add_argument("-o", "--output", default="data/output.txt", help="Выходной файл")
    parser.add_argument("-m", "--mode", choices=["process", "analyze", "stats"], default="process", help="Режим работы")
    parser.add_argument("-v", "--verbose", action="store_true", help="Подробный вывод")
    parser.add_argument("--slice-thickness", type=float, default=None, help="Толщина нарезки (мм)")
    parser.add_argument("--marinade", type=str, default=None, help="Название маринада")
    parser.add_argument("--heat-temp", type=int, default=None, help="Температура обжарки (C)")
    return parser.parse_args()


def load_data(path: Path) -> list[str]:
    if not path.exists():
        raise FileNotFoundError(f"Файл не найден: {path}")
    if path.is_dir():
        raise IsADirectoryError(f"Это папка, а не файл: {path}")
    text = path.read_text(encoding="utf-8")
    return [line.strip() for line in text.splitlines() if line.strip()]


def save_data(path: Path, items: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(items), encoding="utf-8")


def get_operations(args: argparse.Namespace) -> list:
    ops = []
    if args.slice_thickness is not None:
        ops.append(create_slicer(args.slice_thickness))
    if args.marinade is not None:
        ops.append(create_marinator(args.marinade))
    if args.heat_temp is not None:
        ops.append(create_heater(args.heat_temp))

    if args.verbose:
        ops = [log_calls(op) for op in ops]
    return ops


def mode_process(items: list[str], ops: list) -> list[str]:
    if not ops:
        print("Предупреждение: фильтры не заданы, возвращаю исходный список")
        write_log("WARNING", "Фильтры не заданы")
        return items

    current = items
    for op in ops:
        current = CookingPipeline([op]).process(current)
        write_log("INFO", f"Операция {op.__name__}: элементов {len(current)}")
    return current


def mode_analyze(items: list[str], ops: list) -> None:
    dish = Recipe(items)
    for op in ops:
        dish(op)
        write_log("INFO", f"Анализ: применена операция {op.__name__}")
    print(dish)
    print("Всего:", len(dish))
    print("История:", dish.history())


def mode_stats(items: list[str]) -> None:
    print("Всего ингредиентов:", len(items))
    print("Уникальных:", len(set(items)))
    if items:
        print("Самый короткий:", min(items, key=len))
        print("Самый длинный:", max(items, key=len))
    write_log("INFO", f"Статистика: всего {len(items)}, уникальных {len(set(items))}")


def main() -> int:
    args = parse_args()
    write_log("INFO", f"Запуск утилиты v{__version__}")
    write_log("INFO", f"Аргументы: input={args.input}, output={args.output}, mode={args.mode}")

    in_path = Path(args.input)
    out_path = Path(args.output)

    try:
        items = load_data(in_path)
    except (FileNotFoundError, IsADirectoryError, PermissionError) as e:
        print("Ошибка:", e)
        write_log("ERROR", str(e))
        return 1
    except UnicodeDecodeError:
        msg = f"Битый формат или неверная кодировка файла: {in_path}"
        print("Ошибка:", msg)
        write_log("ERROR", msg)
        return 3

    if not items:
        print("Предупреждение: файл пустой")
        write_log("WARNING", f"Файл пустой: {in_path}")
    else:
        write_log("INFO", f"Загружен файл {in_path} ({len(items)} строк)")

    ops = get_operations(args)

    if args.mode == "process":
        result = mode_process(items, ops)
        try:
            save_data(out_path, result)
        except PermissionError:
            msg = f"Нет прав на запись: {out_path}"
            print("Ошибка:", msg)
            write_log("ERROR", msg)
            return 2
        write_log("INFO", f"Сохранено в {out_path} ({len(result)} строк)")
        print("Готово! Результат в", out_path)

    elif args.mode == "analyze":
        mode_analyze(items, ops)

    elif args.mode == "stats":
        mode_stats(items)

    write_log("INFO", "Завершение работы")
    return 0


if __name__ == "__main__":
    sys.exit(main())