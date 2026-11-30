import functools
from typing import Any, Callable

def log_calls(func): # декоратор, который принимает функцию
    @functools.wraps(func) # копируем метаданные __name__ и __doc__ в wrapper, чтобы не потерялось имя
    def wrapper(*args, **kwargs): # в обертку передаем args(обращение как в кортеже) и kwargs(обращение как в словаре)
        print(f"[LOG] Вызов '{func.__name__}' с аргументами {args}")
        result = func(*args, **kwargs)
        print(f"[LOG] Результат: {result}")
        return result
    return wrapper


def count_calls(func): # счётчик вызовов функции
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


def retry(times=3): # пытаемся выполнить программу 3 раза, возвращаем обертку
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == times - 1:
                        raise e
            return None
        return wrapper
    return decorator