import pytest

from app.__main__ import main
from app.calculator import add, divide


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_divide():
    assert divide(10, 2) == 5.0
    assert divide(-9, 2) == -4.5


def test_divide_by_zero():
    with pytest.raises(ValueError, match="Деление на ноль невозможно"):
        divide(10, 0)


@pytest.mark.parametrize(("args", "output"), [
    (["add", "2", "3"], "5"),
    (["divide", "-9", "2"], "-4.5"),
])
def test_cli_prints_result(args, output, capsys):
    assert main(args) == 0
    assert capsys.readouterr().out.strip() == output


def test_cli_reports_zero_division(capsys):
    with pytest.raises(SystemExit) as error:
        main(["divide", "10", "0"])
    assert error.value.code == 2
    assert "Деление на ноль невозможно" in capsys.readouterr().err
