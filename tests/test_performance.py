from reports.performance import PerformanceReport


def test_performance_report():

    lines = [
        {"position": "DevOps Engineer", "performance": "4.9"},
        {"position": "Backend Developer", "performance": "4.8"},
        {"position": "Frontend Developer", "performance": "4.7"},
    ]

    report = PerformanceReport()
    report.calculate_report(lines)
    result = report.table()

    assert result[0] == ["position", "performance"]
    assert result[1:] == [
        ["DevOps Engineer", 4.9],
        ["Backend Developer", 4.8],
        ["Frontend Developer", 4.7],
    ]
    backend_dev_line = [
        line for line in result[1:] if line[0] == "Backend Developer"][0]
    assert backend_dev_line[1] == 4.8


def test_performance_report_to_invalid_values():

    lines = [
        {"position": "Backend Developer", "performance": "chto-to neponyatnoe:)"},
        {"position": "Backend Developer", "performance": None},
        {"position": "Backend Developer", "performance": "4.8"},
    ]

    report = PerformanceReport()
    report.calculate_report(lines)
    result = report.table()

    assert result == [
        ["position", "performance"],
        ["Backend Developer", 4.8],
    ]
