from abc import ABC, abstractmethod
from typing import Any, Dict, List


class BaseReport(ABC):
    """Базовый интерфейс для всех отчётов."""

    @abstractmethod
    def calculate_report(self, lines: List[Dict[str, Any]]):
        """Метод, выполняющий расчёт отчёта."""
        pass

    @abstractmethod
    def table(self) -> List[List[Any]]:
        """Метод, возвращающий таблицу."""
        pass
