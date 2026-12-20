"""Тесты фабрик фильтрации."""

import pytest
from src.finance_tracker.factories import (
    create_amount_filter, create_category_filter,
    create_date_range_filter, create_pipeline,
)

TX = {"amount": 100.0, "category": "еда", "date": "2026-11-10", "type": "expense"}

def test_category_filter_match():
    assert create_category_filter("еда")(TX)

def test_category_filter_case_insensitive():
    assert create_category_filter("ЕДА")(TX)

def test_amount_filter_match():
    assert create_amount_filter(100)(TX)

def test_amount_filter_rejects_small_amount():
    assert not create_amount_filter(101)(TX)

def test_amount_filter_rejects_negative_limit():
    with pytest.raises(ValueError):
        create_amount_filter(-1)

def test_date_range_includes_boundaries():
    assert create_date_range_filter("2026-11-10", "2026-11-10")(TX)

def test_date_range_rejects_reversed_dates():
    with pytest.raises(ValueError):
        create_date_range_filter("2026-11-11", "2026-11-01")

def test_pipeline_applies_all_filters():
    assert create_pipeline([create_category_filter("еда"), create_amount_filter(50)])([TX]) == [TX]

def test_pipeline_empty_input():
    assert create_pipeline([])([]) == []


def test_date_range_rejects_invalid_date():
    with pytest.raises(ValueError):
        create_date_range_filter("2026-02-30", "2026-03-01")

def test_pipeline_keeps_original_input_unchanged():
    original = [dict(TX)]
    create_pipeline([create_category_filter("другое")])(original)
    assert original == [TX]
