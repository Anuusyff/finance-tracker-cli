"""Декораторы для журналирования, подсчёта и измерения вызовов."""

from functools import wraps
import logging
import time
from typing import Callable

logger = logging.getLogger(__name__)


def log_calls(func):
    """Записать в лог имя функции перед её выполнением."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug("Вызов функции %s", func.__name__)
        return func(*args, **kwargs)
    return wrapper


def count_calls(func):
    """Считать количество вызовов декорированной функции."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper


def measure_time(func):
    """Новый декоратор: записать длительность выполнения функции."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        started = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - started
            logger.debug(
                "Функция %s выполнена за %.6f сек.", func.__name__, elapsed
            )
    return wrapper


def retry(attempts: int = 3):
    """Повторить вызов функции при исключении указанное число раз."""
    if attempts < 1:
        raise ValueError("Число попыток должно быть не меньше 1")
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(attempts):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == attempts - 1:
                        raise
                    logger.warning("Повторный вызов %s: попытка %s", func.__name__, attempt + 2)
        return wrapper
    return decorator


def cache_result(func):
    """Кэшировать результат функции для повторяющихся хешируемых аргументов."""
    cache = {}
    @wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        try:
            if key not in cache:
                cache[key] = func(*args, **kwargs)
            return cache[key]
        except TypeError:
            return func(*args, **kwargs)
    wrapper.cache = cache
    return wrapper
