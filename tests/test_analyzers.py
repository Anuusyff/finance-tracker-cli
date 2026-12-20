"""Тесты класса FinanceTracker и его конструкторов."""

import json
import pytest
from src.finance_tracker import FinanceTracker

DATA = [
    {"amount": 1000, "category": "зарплата", "date": "2026-11-01", "type": "income"},
    {"amount": 200, "category": "еда", "date": "2026-11-02", "type": "expense"},
    {"amount": 100, "category": "транспорт", "date": "2026-11-03", "type": "expense"},
]

def test_from_json(tmp_path):
    path = tmp_path / "data.json"
    path.write_text(json.dumps(DATA), encoding="utf-8")
    assert len(FinanceTracker.from_json(path)) == 3

def test_from_csv(tmp_path):
    path = tmp_path / "data.csv"
    path.write_text("amount,category,date,type\n100,еда,2026-11-02,expense\n", encoding="utf-8")
    assert FinanceTracker.from_csv(path).total_expense == 100

def test_missing_json_file():
    with pytest.raises(FileNotFoundError):
        FinanceTracker.from_json("missing.json")

def test_invalid_transaction_type():
    bad = [{"amount": 2, "category": "x", "date": "2026-01-01", "type": "other"}]
    with pytest.raises(ValueError):
        FinanceTracker(bad)

def test_financial_totals():
    tracker = FinanceTracker(DATA)
    assert tracker.total_income == 1000
    assert tracker.total_expense == 300
    assert tracker.balance == 700

def test_average_expense():
    assert FinanceTracker(DATA).average_expense == 150

def test_average_expense_without_expenses():
    assert FinanceTracker([DATA[0]]).average_expense == 0.0

def test_expenses_by_category():
    assert FinanceTracker(DATA).expenses_by_category() == {"еда": 200.0, "транспорт": 100.0}

def test_magic_methods_and_encapsulation():
    tracker = FinanceTracker(DATA)
    assert len(tracker) == 3
    assert "3 транзакций" in str(tracker)
    assert len(tracker()) == 3
    assert len(list(iter(tracker))) == 3
    copy = tracker.transactions
    copy.clear()
    assert len(tracker) == 3


def test_empty_tracker_statistics():
    assert FinanceTracker([]).statistics() == {
        "transactions_count": 0,
        "total_income": 0.0,
        "total_expense": 0.0,
        "balance": 0.0,
        "average_expense": 0.0,
        "expenses_by_category": {},
    }

@pytest.mark.parametrize("amount", [-1, float("nan"), float("inf"), float("-inf")])
def test_invalid_amount_is_rejected(amount):
    transaction = {"amount": amount, "category": "еда", "date": "2026-11-01", "type": "expense"}
    with pytest.raises(ValueError):
        FinanceTracker([transaction])

def test_invalid_date_is_rejected():
    transaction = {"amount": 10, "category": "еда", "date": "not-a-date", "type": "expense"}
    with pytest.raises(ValueError):
        FinanceTracker([transaction])

def test_statistics_match_individual_properties():
    tracker = FinanceTracker(DATA)
    result = tracker.statistics()
    assert result["total_income"] == tracker.total_income
    assert result["total_expense"] == tracker.total_expense
    assert result["balance"] == tracker.balance
    assert result["average_expense"] == tracker.average_expense
    assert result["expenses_by_category"] == tracker.expenses_by_category()
