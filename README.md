# finance-tracker-cli — трекер личных финансов

Консольная утилита для учёта доходов и расходов. Она читает список транзакций из JSON или CSV, фильтрует операции по категории, минимальной сумме и диапазону дат, рассчитывает доходы, расходы, баланс, расходы по категориям и средний расход.

## Структура проекта

```text
finance-tracker-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── profile_timeit.py
├── data/
│   ├── transactions.json
│   └── transactions.csv
├── src/finance_tracker/
│   ├── __init__.py
│   ├── logger.py
│   ├── factories/
│   ├── decorators/
│   ├── analyzers/
│   └── pipeline/
├── tests/
│   ├── __init__.py
│   ├── test_factories.py
│   ├── test_analyzers.py
│   ├── test_pipeline.py
│   └── test_decorators.py
└── examples/
    ├── demo_usage.sh
    └── demo_usage.ps1
```

## Требования и установка

Python 3.10 или новее. В PyCharm откройте корневую папку проекта, создайте виртуальное окружение и в терминале выполните:

```powershell
python -m pip install -r requirements.txt
```

## Формат входных данных

JSON — список словарей. Каждая транзакция содержит `amount` (число), `category` (строка), `date` (YYYY-MM-DD), `type` (`income` или `expense`). Пример находится в `data/transactions.json`. Также поддерживается CSV с заголовками `amount,category,date,type`.

## Аргументы CLI

| Аргумент | Назначение |
|---|---|
| `-i`, `--input` | обязательный путь к JSON/CSV |
| `-o`, `--output` | обязательный путь к JSON-результату |
| `-m`, `--mode` | обязательный режим: `process`, `analyze`, `stats` |
| `-v`, `--verbose` | подробный DEBUG-лог |
| `--category` | фильтр по категории |
| `--min-amount` | минимальная сумма |
| `--start` | начальная дата диапазона |
| `--end` | конечная дата диапазона |

## Примеры запуска

```powershell
python main.py --help
python main.py -i data/transactions.json -o data/output.json --mode process --category продукты
python main.py -i data/transactions.json -o data/output.json --mode analyze --min-amount 2000
python main.py -i data/transactions.json -o data/output.json --mode stats --start 2026-11-01 --end 2026-11-30
python main.py -i data/transactions.csv -o data/output.json --mode stats --verbose
```

Результат сохраняется в JSON. Логи выводятся в консоль и дописываются в `data/app.log`. Коды завершения: `0` — успех, `1` — ошибка файла/ввода-вывода, `2` — ошибка аргументов argparse, `3` — некорректные данные.

## Тесты и покрытие

```powershell
python -m pytest tests/ -v
coverage run --source=src/finance_tracker -m pytest tests/
coverage report -m
```

Контрольная проверка текущей версии: 40 тестов пройдены, покрытие пакета `src/finance_tracker` — 97%. При повторной проверке на другом компьютере показатели могут незначительно отличаться.

## Профилирование

```powershell
python -m cProfile -s cumulative main.py -i data/transactions.json --output data/profile_stats.json --mode stats
python profile_timeit.py
```

`cProfile` показывает наиболее затратные функции. `profile_timeit.py` сравнивает два фильтра и время трёх режимов CLI. Фактические цифры зависят от компьютера и версии Python.

## Пример команд для PowerShell

Команды также собраны в `examples/demo_usage.ps1`. Для Linux/macOS есть `examples/demo_usage.sh`.

## Авторство

Перед сдачей заполните личные данные:

- Автор: [Фамилия Имя]
- Группа: [номер группы]
- GitHub: [ссылка на публичный репозиторий]
