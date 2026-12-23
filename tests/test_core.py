import pytest

from pointsworth import breakeven_cash, cents_per_point, compare


def test_simple_award():
    # $250 for 25,000 points is exactly one cent each.
    assert cents_per_point(250, 25_000) == pytest.approx(1.0)


def test_fees_lower_the_value():
    assert cents_per_point(255.60, 25_000, fees=5.60) == pytest.approx(1.0)


def test_points_you_would_have_earned_count_as_a_cost():
    # Paying $500 at 10x would earn 5,000 points, so the real cost is 50,000.
    assert cents_per_point(500, 45_000, earn_rate=10) == pytest.approx(1.0)


def test_fees_above_the_cash_price_give_a_negative_value():
    assert cents_per_point(100, 10_000, fees=150) == pytest.approx(-0.5)


@pytest.mark.parametrize(
    ("cash", "verdict"), [(300, "points"), (200, "cash"), (250, "even")]
)
def test_verdict(cash, verdict):
    assert compare(cash, 25_000, value=1.0).verdict == verdict


def test_breakeven_price_is_an_even_trade():
    price = breakeven_cash(40_000, value=1.2, fees=11.20)
    assert price == pytest.approx(491.20)
    assert compare(price, 40_000, value=1.2, fees=11.20).verdict == "even"


@pytest.mark.parametrize(
    ("cash", "points", "fees", "earn"),
    [
        (0, 25_000, 0, 0),
        (250, 0, 0, 0),
        (250, -1, 0, 0),
        (250, 25_000, -5, 0),
        (250, 25_000, 0, -1),
        (float("nan"), 25_000, 0, 0),
        (float("inf"), 25_000, 0, 0),
    ],
)
def test_bad_numbers_are_rejected(cash, points, fees, earn):
    with pytest.raises(ValueError):
        cents_per_point(cash, points, fees, earn)
