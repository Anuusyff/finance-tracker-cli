"""Измерение времени двух функций и трёх CLI-режимов."""

import json
import subprocess
import sys
import timeit
from pathlib import Path
from src.finance_tracker import create_amount_filter, create_category_filter

DATA = json.loads(Path("data/transactions.json").read_text(encoding="utf-8"))
amount_filter = create_amount_filter(1000)
category_filter = create_category_filter("продукты")

def run_profiles():
    """Показать время 1000 вызовов фабричных фильтров и режимов CLI."""
    for name, statement in [
        ("amount_filter", "amount_filter(DATA[0])"),
        ("category_filter", "category_filter(DATA[0])"),
    ]:
        elapsed = timeit.timeit(statement, number=1000, globals=globals())
        per_call_ms = elapsed
        print(
            f"{name}: {elapsed:.6f} сек. за 1000 вызовов; "
            f"{per_call_ms:.6f} мс за вызов"
        )
    for mode in ("process", "analyze", "stats"):
        command = [
            sys.executable, "main.py", "-i", "data/transactions.json",
            "-o", f"data/profile_{mode}.json", "--mode", mode,
        ]
        started = timeit.default_timer()
        subprocess.run(command, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"mode {mode}: {timeit.default_timer() - started:.6f} сек.")

if __name__ == "__main__":
    run_profiles()
