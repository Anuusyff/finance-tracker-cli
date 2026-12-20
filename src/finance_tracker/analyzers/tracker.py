"""Класс хранения и анализа списка финансовых транзакций."""

import csv
import json
import math
from pathlib import Path
from collections import defaultdict
from ..decorators import count_calls, log_calls, measure_time

REQUIRED_FIELDS = {"amount", "category", "date", "type"}


class FinanceTracker:
    """Хранит операции и рассчитывает финансовые показатели."""

    def __init__(self, transactions):
        """Создать трекер и проверить каждую переданную транзакцию."""
        self._transactions = []
        for transaction in transactions:
            self._validate_transaction(transaction)
            self._transactions.append(dict(transaction))

    @staticmethod
    def _validate_transaction(transaction):
        if not isinstance(transaction, dict) or not REQUIRED_FIELDS.issubset(transaction):
            raise ValueError("У транзакции должны быть поля amount, category, date, type")
        try:
            amount = float(transaction["amount"])
            from datetime import date
            date.fromisoformat(str(transaction["date"]))
        except (TypeError, ValueError) as error:
            raise ValueError("Некорректная сумма или дата транзакции") from error
        if not math.isfinite(amount):
            raise ValueError("Сумма транзакции должна быть конечным числом")
        if amount < 0:
            raise ValueError("Сумма транзакции не может быть отрицательной")
        if transaction["type"] not in ("income", "expense"):
            raise ValueError("Тип транзакции должен быть income или expense")
        if not str(transaction["category"]).strip():
            raise ValueError("Категория не должна быть пустой")

    @classmethod
    def from_json(cls, path):
        """Создать трекер из JSON-файла."""
        file_path = Path(path)
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            raise ValueError("В JSON должен находиться список транзакций")
        return cls(data)

    @classmethod
    def from_csv(cls, path):
        """Создать трекер из CSV-файла."""
        file_path = Path(path)
        with file_path.open("r", encoding="utf-8-sig", newline="") as file:
            rows = list(csv.DictReader(file))
        for row in rows:
            row["amount"] = float(row["amount"])
        return cls(rows)

    def __len__(self):
        """Вернуть число транзакций."""
        return len(self._transactions)

    def __str__(self):
        """Вернуть краткое описание трекера."""
        return f"FinanceTracker: {len(self)} транзакций"

    def __call__(self):
        """Вернуть копию списка транзакций."""
        return self.transactions

    def __iter__(self):
        """Позволить перебирать транзакции в цикле."""
        return iter(self._transactions)

    @property
    def transactions(self):
        """Вернуть копию операций, не раскрывая внутренний список."""
        return [dict(item) for item in self._transactions]

    @log_calls
    @count_calls
    @measure_time
    def filter(self, predicates):
        """Вернуть новый трекер, содержащий операции по всем фильтрам."""
        from ..factories import create_pipeline
        selected = create_pipeline(predicates)(self._transactions)
        return FinanceTracker(selected)

    @property
    def total_income(self):
        """Рассчитать сумму доходов."""
        total = sum(
            float(item["amount"])
            for item in self._transactions
            if item["type"] == "income"
        )
        return round(total, 2)

    @property
    def total_expense(self):
        """Рассчитать сумму расходов."""
        total = sum(
            float(item["amount"])
            for item in self._transactions
            if item["type"] == "expense"
        )
        return round(total, 2)

    @property
    def balance(self):
        """Рассчитать баланс: доходы минус расходы."""
        return round(self.total_income - self.total_expense, 2)

    @property
    def average_expense(self):
        """Рассчитать средний расход; для пустого списка вернуть 0."""
        expenses = [float(t["amount"]) for t in self._transactions if t["type"] == "expense"]
        return round(sum(expenses) / len(expenses), 2) if expenses else 0.0

    def expenses_by_category(self):
        """Сгруппировать расходы по категориям."""
        totals = defaultdict(float)
        for transaction in self._transactions:
            if transaction["type"] == "expense":
                totals[str(transaction["category"])] += float(transaction["amount"])
        return {key: round(value, 2) for key, value in sorted(totals.items())}

    def statistics(self):
        """Рассчитать все показатели за один проход по транзакциям.

        Однопроходный расчёт уменьшает повторный обход списка при формировании
        полного отчёта: доходы, расходы, среднее и категории считаются вместе.
        """
        income = 0.0
        expense = 0.0
        expense_count = 0
        categories = defaultdict(float)

        for transaction in self._transactions:
            amount = float(transaction["amount"])
            if transaction["type"] == "income":
                income += amount
            else:
                expense += amount
                expense_count += 1
                categories[str(transaction["category"])] += amount

        income = round(income, 2)
        expense = round(expense, 2)
        return {
            "transactions_count": len(self),
            "total_income": income,
            "total_expense": expense,
            "balance": round(income - expense, 2),
            "average_expense": round(expense / expense_count, 2) if expense_count else 0.0,
            "expenses_by_category": {
                key: round(value, 2) for key, value in sorted(categories.items())
            },
        }

    def save_json(self, path):
        """Сохранить текущие транзакции в JSON."""
        file_path = Path(path)
        file_path.parent.mkdir(parents=True, exist_ok=True)
        with file_path.open("w", encoding="utf-8") as file:
            json.dump(self._transactions, file, ensure_ascii=False, indent=2)
