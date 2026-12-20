"""Тесты конвейера и CLI."""

import json
from argparse import Namespace
from src.finance_tracker.pipeline import TransactionPipeline
from src.finance_tracker.factories import create_category_filter
from main import main

DATA = [{"amount": 10, "category": "еда", "date": "2026-11-01", "type": "expense"}]

def test_pipeline_filters_and_saves(tmp_path):
    output = tmp_path / "nested" / "result.json"
    pipeline = TransactionPipeline([create_category_filter("еда")])
    result = pipeline.run(DATA, output)
    assert len(result) == 1
    assert json.loads(output.read_text(encoding="utf-8"))[0]["category"] == "еда"

def test_pipeline_empty_result():
    pipeline = TransactionPipeline([create_category_filter("другое")])
    assert pipeline(DATA) == []
    assert len(pipeline) == 0

def test_cli_stats_mode(tmp_path):
    source = tmp_path / "in.json"
    output = tmp_path / "out.json"
    source.write_text(json.dumps(DATA), encoding="utf-8")
    code = main(["-i", str(source), "-o", str(output), "-m", "stats"])
    assert code == 0
    assert json.loads(output.read_text(encoding="utf-8"))["total_expense"] == 10

def test_cli_missing_input_returns_code_one(tmp_path):
    code = main([
        "-i", str(tmp_path / "absent.json"),
        "-o", str(tmp_path / "out.json"), "-m", "stats",
    ])
    assert code == 1


def test_cli_invalid_json_returns_code_three(tmp_path):
    source = tmp_path / "broken.json"
    output = tmp_path / "out.json"
    source.write_text("{broken", encoding="utf-8")
    assert main(["-i", str(source), "-o", str(output), "-m", "stats"]) == 3
