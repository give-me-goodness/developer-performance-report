import csv

from typing import Any, Dict, List
from pathlib import Path


class CSVReadError(Exception):
    """Исключения для ошибок обработки файлов."""
    pass


class CSVReader:
    """
    Класс, отвечающий за чтение CSV файлов и
    объединение в один список словарей.
    """

    @staticmethod
    def read_files(file_paths: List[str]) -> List[Dict[str, Any]]:
        if not file_paths:
            raise CSVReadError("Отсутствуют файлы для чтения.")

        lines: List[Dict[str, Any]] = []

        for path_str in file_paths:
            path = Path(path_str)

            if not path.exists():
                raise CSVReadError(f"Файл не найден: {path_str}")

            with path.open("r", encoding="utf-8") as f:
                reader = csv.DictReader(f)

                for line in reader:
                    lines.append(line)

        return lines
