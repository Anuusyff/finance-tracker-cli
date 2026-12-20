"""Точка входа: консольный интерфейс трекера личных финансов."""

import argparse
import json
import logging
import sys
from pathlib import Path

from src.finance_tracker import (
    FinanceTracker, TransactionPipeline, create_amount_filter,
    create_category_filter, create_date_range_filter,
)
from src.finance_tracker.logger import setup_logging

logger = logging.getLogger(__name__)


def build_parser():
    """Создать парсер обязательных и предметных аргументов CLI."""
    parser = argparse.ArgumentParser(
        description="Трекер личных финансов: доходы, расходы и баланс."
    )
    parser.add_argument("-i", "--input", required=True, help="входной JSON или CSV файл")
    parser.add_argument("-o", "--output", required=True, help="путь для JSON-результата")
    parser.add_argument(
        "-m", "--mode", required=True,
        choices=("process", "analyze", "stats"), help="режим работы"
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true",
        help="включить подробный DEBUG-лог"
    )
    parser.add_argument("--category", help="оставить операции выбранной категории")
    parser.add_argument("--min-amount", type=float, help="минимальная сумма операции")
    parser.add_argument("--start", help="начальная дата YYYY-MM-DD (включительно)")
    parser.add_argument("--end", help="конечная дата YYYY-MM-DD (включительно)")
    return parser


def load_tracker(path):
    """Загрузить транзакции из JSON или CSV по расширению файла."""
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Входной файл не найден: {file_path}")
    if file_path.suffix.lower() == ".json":
        return FinanceTracker.from_json(file_path)
    if file_path.suffix.lower() == ".csv":
        return FinanceTracker.from_csv(file_path)
    raise ValueError("Поддерживаются только файлы .json и .csv")


def make_filters(args):
    """Сформировать фильтры из переданных пользователем аргументов."""
    filters = []
    if args.category:
        filters.append(create_category_filter(args.category))
    if args.min_amount is not None:
        filters.append(create_amount_filter(args.min_amount))
    if args.start or args.end:
        if not args.start or not args.end:
            raise ValueError("Для фильтра по датам укажите одновременно --start и --end")
        filters.append(create_date_range_filter(args.start, args.end))
    return filters


def run(args):
    """Выполнить выбранный режим и сохранить JSON-результат."""
    tracker = load_tracker(args.input)
    filters = make_filters(args)
    logger.info("Загружено транзакций: %s", len(tracker))
    if args.mode == "process":
        pipeline = TransactionPipeline(filters)
        result = pipeline.run(tracker.transactions, args.output)
        logger.info("Обработано и сохранено транзакций: %s", len(result))
        return 0
    filtered = tracker.filter(filters) if filters else tracker
    if args.mode == "analyze":
        result_data = {
            "filtered_transactions": filtered.transactions,
            "statistics": filtered.statistics(),
        }
    else:
        result_data = filtered.statistics()
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as file:
        json.dump(result_data, file, ensure_ascii=False, indent=2)
    logger.info("Результат режима %s сохранён: %s", args.mode, output_path)
    logger.debug("Итоговые данные: %s", result_data)
    return 0


def main(argv=None):
    """Разобрать аргументы, настроить логирование и обработать ошибки."""
    parser = build_parser()
    args = parser.parse_args(argv)
    setup_logging(args.verbose)
    try:
        return run(args)
    except FileNotFoundError as error:
        logger.error("Ошибка файла: %s", error)
        return 1
    except (ValueError, json.JSONDecodeError, KeyError) as error:
        logger.error("Некорректные данные: %s", error)
        return 3
    except OSError as error:
        logger.error("Ошибка ввода-вывода: %s", error)
        return 1


if __name__ == "__main__":
    sys.exit(main())
