#!/usr/bin/env bash
# Примеры запуска трекера личных финансов.
python main.py --help
python main.py -i data/transactions.json -o data/output.json --mode process --category продукты
python main.py -i data/transactions.json -o data/output.json --mode analyze --min-amount 2000
python main.py -i data/transactions.json -o data/output.json --mode stats --start 2026-11-01 --end 2026-11-30
