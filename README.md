# finance-tracker-cli — трекер личных финансов

Консольная программа на Python для учёта личных доходов и расходов. Она загружает транзакции из JSON или CSV, фильтрует операции по категории, минимальной сумме и диапазону дат, а также рассчитывает доходы, расходы, баланс, средний расход и расходы по категориям.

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
├── src/
│   ├── __init__.py
│   └── finance_tracker/
│       ├── __init__.py
│       ├── logger.py
│       ├── factories/
│       ├── decorators/
│       ├── analyzers/
│       └── pipeline/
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

Для работы требуется Python 3.10 или новее.

1. Откройте корневую папку проекта в PyCharm.
2. Активируйте виртуальное окружение.
3. Откройте PowerShell в папке проекта и установите зависимости:

```powershell
python -m pip install -r requirements.txt
```

## Формат входных данных

Поддерживаются два формата:

- **JSON** — список словарей с полями `amount`, `category`, `date`, `type`.
- **CSV** — таблица с заголовками `amount,category,date,type`.

Поле `amount` содержит сумму операции, `category` — категорию, `date` — дату в формате `YYYY-MM-DD`, `type` — тип операции (`income` или `expense`).

Примеры входных файлов находятся в папке `data/`.

## Аргументы командной строки

| Аргумент | Назначение |
|---|---|
| `-i`, `--input` | Путь к входному JSON- или CSV-файлу |
| `-o`, `--output` | Путь для сохранения результата в JSON |
| `-m`, `--mode` | Режим работы: `process`, `analyze` или `stats` |
| `-v`, `--verbose` | Включение подробного DEBUG-логирования |
| `--category` | Фильтр по категории |
| `--min-amount` | Минимальная сумма транзакции |
| `--start` | Начальная дата диапазона |
| `--end` | Конечная дата диапазона |

## Примеры запуска

Все команды выполняются из корневой папки проекта в PowerShell.

Посмотреть справку:

```powershell
python main.py --help
```

Обработать транзакции выбранной категории:

```powershell
python main.py -i data/transactions.json -o data/output.json --mode process --category продукты
```

Проанализировать операции с минимальной суммой:

```powershell
python main.py -i data/transactions.json -o data/output.json --mode analyze --min-amount 2000
```

Рассчитать статистику за период:

```powershell
python main.py -i data/transactions.json -o data/output.json --mode stats --start 2026-11-01 --end 2026-11-30
```

Загрузить CSV и включить подробное логирование:

```powershell
python main.py -i data/transactions.csv -o data/output.json --mode stats --verbose
```

Результат сохраняется в JSON. Логи выводятся в консоль и записываются в `data/app.log`.

Коды завершения:
- `0` — программа выполнена успешно;
- `1` — ошибка файла или ввода-вывода;
- `2` — ошибка аргументов командной строки;
- `3` — некорректные входные данные.

## Тестирование

Для запуска тестов выполните:

```powershell
python -m pytest tests/ -v
```

Для проверки покрытия кода:

```powershell
python -m coverage run --source=src/finance_tracker -m pytest tests/ -q
python -m coverage report -m
```

Результат контрольной проверки текущей версии:
- пройдено 40 тестов;
- покрытие пакета `src/finance_tracker` — 97%.

Показатели могут отличаться при запуске на другом компьютере.

## Профилирование и оптимизация

Для профилирования программы используется стандартный модуль `cProfile`:

```powershell
python -m cProfile -s cumulative -o data/profile_stats.prof main.py -i data/transactions.json -o data/output.json --mode stats
```

Для измерения времени работы фильтров и режимов CLI:

```powershell
python profile_timeit.py
```

В проекте оптимизирован метод расчёта статистики: необходимые показатели вычисляются за один проход по транзакциям, вместо повторного обхода списка для каждого показателя.

Фактическое время выполнения зависит от компьютера и версии Python.

## Примеры команд

Дополнительные примеры запуска находятся в папке `examples/`:
- `demo_usage.ps1` — команды для Windows PowerShell;
- `demo_usage.sh` — команды для Linux и macOS.

## Авторство

- **Автор:** Баженова Анна
- **Группа:** ИТ-3
- **GitHub:** https://github.com/Anuusyff/finance-tracker-cli