import argparse
from tabulate import tabulate

from service.csv_reader import CSVReadError, CSVReader
from constants import AVAILABLE_REPORTS


def run_main():
    parser = argparse.ArgumentParser(
        description="Отчёт эффективносчти работы сотрудников")
    parser.add_argument(
        "--files", nargs="+",
        required=True,
        help="Список CSV-файлов для анализа")
    parser.add_argument(
        "--report",
        required=True,
        choices=AVAILABLE_REPORTS.keys(),
        help="Тип отчёта")
    args = parser.parse_args()

    try:
        lines = CSVReader.read_files(args.files)
    except CSVReadError as e:
        print(f"Ошибка: {e}")
        return

    report_class = AVAILABLE_REPORTS[args.report]
    report = report_class()
    report.calculate_report(lines)
    table = report.table()[1:]

    numbered_table = [[i+1] + row for i, row in enumerate(table)]

    headers = ["№", "position", "performance"]

    print(tabulate(numbered_table, headers=headers, tablefmt="plain"))


if __name__ == "__main__":
    run_main()
