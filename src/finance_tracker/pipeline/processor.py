"""Последовательная обработка, фильтрация и сохранение операций."""

from pathlib import Path
from ..analyzers import FinanceTracker
from ..factories import create_pipeline


class TransactionPipeline:
    """Конвейер: фильтрация → создание трекера → сохранение результата."""

    def __init__(self, filters=()):
        """Создать конвейер с последовательностью фильтров."""
        self._filters = list(filters)
        self._result = []

    def __call__(self, transactions):
        """Применить фильтры к списку транзакций."""
        self._result = create_pipeline(self._filters)(transactions)
        return [dict(item) for item in self._result]

    def __len__(self):
        """Вернуть количество операций после последнего запуска."""
        return len(self._result)

    def __iter__(self):
        """Перебирать результат последнего запуска."""
        return iter(self._result)

    def run(self, transactions, output_path):
        """Обработать операции и сохранить результат в JSON."""
        result = FinanceTracker(self(transactions))
        result.save_json(Path(output_path))
        return result
