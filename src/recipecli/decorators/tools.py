"""Модуль с декораторами для логирования, подсчёта вызовов и повтора операций."""

import logging
import functools
from typing import Any, Callable
logger = logging.getLogger("recipecli")

def log_calls(func: Callable[..., Any]) -> Callable[..., Any]: 
    """Логирует имя вызываемой функции, её аргументы и возвращаемый результат."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug(f"Вызов '{func.__name__}' с аргументами {args}") # меняем на логгер
        result = func(*args, **kwargs)
        logger.debug(f"Результат: {result}") # меняем на логгер
        return result
    return wrapper


def count_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Подсчитывает количество вызовов декорируемой функции в атрибуте call_count."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Повторяет вызов функции при возникновении исключения указанное число раз."""
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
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