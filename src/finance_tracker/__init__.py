"""Пакет консольного трекера личных финансов."""

from .analyzers import FinanceTracker
from .factories import (
    create_amount_filter, create_category_filter,
    create_date_range_filter, create_pipeline,
)
from .pipeline import TransactionPipeline

__version__ = "1.0.0"
__all__ = [
    "FinanceTracker", "TransactionPipeline", "create_amount_filter",
    "create_category_filter", "create_date_range_filter", "create_pipeline",
]
