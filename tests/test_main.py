import pytest
from main import run_main


def test_main_output(tmp_path, capsys):
    file = tmp_path / "test.csv"
    file.write_text(
        "name,position,performance\n"
        "Alexander,Backend Developer,4.8\n",
        encoding="utf-8"
    )

    args = ["prog", "--files", str(file), "--report", "performance"]

    pytest.MonkeyPatch().setattr("sys.argv", args)

    run_main()
    captured = capsys.readouterr().out

    assert "Backend Developer" in captured
    assert "4.8" in captured
