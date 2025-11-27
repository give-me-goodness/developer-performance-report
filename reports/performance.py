from typing import Any, Dict, List

from .base import BaseReport


class PerformanceReport(BaseReport):
    """Отчёт по средней эффективности сотрудников."""

    def __init__(self):
        self.result = []

    def calculate_report(self, lines: List[Dict[str, Any]]):

        if not lines:
            self.result = []
            return

        groups = {}

        for line in lines:
            position = line.get("position")
            performance = line.get("performance")

            if not position or not performance:
                continue

            try:
                performance = float(performance)
            except (ValueError, TypeError):
                continue

            groups.setdefault(position, []).append(performance)

        average_value = []

        for position, values in groups.items():
            if not values:
                continue

            average_performance = sum(values) / len(values)
            average_value.append(
                [position, round(average_performance, ndigits=2)])

        average_value.sort(key=lambda x: x[1], reverse=True)
        self.result = average_value

    def table(self) -> List[List[Any]]:
        return [["position", "performance"]] + self.result
