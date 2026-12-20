"""Тесты декораторов проекта."""

import pytest
from src.finance_tracker.decorators import (
    cache_result, count_calls, log_calls, measure_time, retry,
)


def test_count_calls_counts_invocations():
    @count_calls
    def add(a, b):
        return a + b
    assert add(2, 3) == 5
    assert add(1, 1) == 2
    assert add.calls == 2


def test_log_calls_preserves_function_name():
    @log_calls
    def sample():
        return "ok"
    assert sample.__name__ == "sample"
    assert sample() == "ok"


def test_measure_time_returns_original_result():
    @measure_time
    def sample(value):
        return value * 2
    assert sample(4) == 8


def test_retry_repeats_until_success():
    state = {"calls": 0}
    @retry(attempts=3)
    def sometimes_fails():
        state["calls"] += 1
        if state["calls"] < 2:
            raise RuntimeError("temporary")
        return "done"
    assert sometimes_fails() == "done"
    assert state["calls"] == 2


def test_retry_raises_after_last_attempt():
    @retry(attempts=2)
    def always_fails():
        raise RuntimeError("fail")
    with pytest.raises(RuntimeError):
        always_fails()


def test_retry_rejects_zero_attempts():
    with pytest.raises(ValueError):
        retry(attempts=0)


def test_cache_result_reuses_value():
    calls = {"count": 0}
    @cache_result
    def calculate(value):
        calls["count"] += 1
        return value * 3
    assert calculate(5) == 15
    assert calculate(5) == 15
    assert calls["count"] == 1


def test_cache_result_handles_unhashable_arguments():
    @cache_result
    def get_length(values):
        return len(values)
    assert get_length([1, 2, 3]) == 3
