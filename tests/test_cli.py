import pytest

from pointsworth.cli import main


def test_recommends_points(capsys):
    assert main(["$420", "25k", "--fees", "5.60", "--value", "1.2"]) == 0
    out = capsys.readouterr().out
    assert "1.66 cents per point" in out
    assert "Book with points." in out


def test_recommends_cash(capsys):
    assert main(["1,000", "150,000", "--value", "1"]) == 0
    assert "Pay cash" in capsys.readouterr().out


@pytest.mark.parametrize(
    "args",
    [
        ["420", "25k"],  # no --value
        ["cheap", "25k", "--value", "1"],
        ["420", "0", "--value", "1"],
        ["420", "25k", "--value", "0"],
    ],
)
def test_bad_input_exits_with_an_error(args):
    with pytest.raises(SystemExit) as error:
        main(args)
    assert error.value.code == 2
