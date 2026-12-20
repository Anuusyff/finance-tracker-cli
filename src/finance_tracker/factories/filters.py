"""Фабрики-замыкания для фильтрации финансовых операций."""

from datetime import date
from typing import Callable, Iterable

Transaction = dict[str, object]


def create_category_filter(category: str) -> Callable[[Transaction], bool]:
    """Создать фильтр транзакций по точному названию категории."""
    expected = category.strip().casefold()
    return lambda transaction: str(transaction["category"]).casefold() == expected


def create_amount_filter(min_amount: float) -> Callable[[Transaction], bool]:
    """Создать фильтр операций с суммой не меньше указанной."""
    if min_amount < 0:
        raise ValueError("Минимальная сумма не может быть отрицательной")
    return lambda transaction: float(transaction["amount"]) >= min_amount


def create_date_range_filter(start: str, end: str) -> Callable[[Transaction], bool]:
    """Создать фильтр по включительному диапазону дат YYYY-MM-DD."""
    start_date = date.fromisoformat(start)
    end_date = date.fromisoformat(end)
    if start_date > end_date:
        raise ValueError("Начальная дата не может быть позже конечной")
    return lambda transaction: (
        start_date <= date.fromisoformat(str(transaction["date"])) <= end_date
    )


def create_pipeline(filters: Iterable[Callable[[Transaction], bool]]):
    """Создать функцию, последовательно применяющую переданные фильтры."""
    saved_filters = tuple(filters)

    def apply(transactions: Iterable[Transaction]) -> list[Transaction]:
        result = list(transactions)
        for predicate in saved_filters:
            result = [item for item in result if predicate(item)]
        return result

    return apply
