import pytest

from service.csv_reader import CSVReader, CSVReadError


def test_read_csv_file(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text(
        "position,performance\n"
        "DevOps Engineer,4.9\n"
        "Backend Developer,4.8\n",
        encoding="utf-8"
    )

    result = CSVReader.read_files([str(file)])

    assert result[0]["position"] == "DevOps Engineer"
    assert result[0]["performance"] == "4.9"
    assert len(result) == 2


def test_missing_file():
    with pytest.raises(CSVReadError):
        CSVReader.read_files(["missing.csv"])


def test_empty_file_list():
    with pytest.raises(CSVReadError):
        CSVReader.read_files([])
