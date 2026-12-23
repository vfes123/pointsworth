"""The math behind pointsworth.

Money is in dollars and point values are in cents, because that is how
travelers usually talk about them ("a $320 flight", "1.4 cents per point").
"""

from __future__ import annotations

import math
from dataclasses import dataclass


def _check(name: str, value: float, *, allow_zero: bool) -> None:
    """Raise ValueError unless value is a usable number."""
    if not math.isfinite(value):
        raise ValueError(f"{name} must be a normal number")
    if value < 0 or (value == 0 and not allow_zero):
        rule = "zero or more" if allow_zero else "more than zero"
        raise ValueError(f"{name} must be {rule}")


def cents_per_point(
    cash_price: float,
    points: float,
    fees: float = 0.0,
    earn_rate: float = 0.0,
) -> float:
    """Return how many cents each point saves you.

    cash_price: the full cash price, taxes included, in dollars.
    points: how many points the award costs.
    fees: cash you still pay on the award booking, in dollars.
    earn_rate: points you would earn per dollar if you paid cash. Booking
        with points means giving these up, so they count as part of the cost.

    The result is negative when the award's fees are higher than the cash price.
    """
    _check("cash price", cash_price, allow_zero=False)
    _check("points", points, allow_zero=False)
    _check("fees", fees, allow_zero=True)
    _check("earn rate", earn_rate, allow_zero=True)

    dollars_saved = cash_price - fees
    points_given_up = cash_price * earn_rate
    return dollars_saved * 100 / (points + points_given_up)


def breakeven_cash(points: float, value: float, fees: float = 0.0) -> float:
    """Return the cash price at which points and cash are an even trade.

    value: what you think one point is worth, in cents.
    If the cash price is above this number, points are the better deal.
    This ignores any points you would earn by paying cash.
    """
    _check("points", points, allow_zero=False)
    _check("value", value, allow_zero=False)
    _check("fees", fees, allow_zero=True)
    return points * value / 100 + fees


@dataclass(frozen=True)
class Comparison:
    """The result of comparing one award booking with its cash price."""

    cpp: float
    value: float

    @property
    def verdict(self) -> str:
        """Return "points", "cash" or "even"."""
        if math.isclose(self.cpp, self.value, rel_tol=1e-9):
            return "even"
        return "points" if self.cpp > self.value else "cash"


def compare(
    cash_price: float,
    points: float,
    value: float,
    fees: float = 0.0,
    earn_rate: float = 0.0,
) -> Comparison:
    """Compare an award with its cash price, given what a point is worth to you."""
    _check("value", value, allow_zero=False)
    return Comparison(cents_per_point(cash_price, points, fees, earn_rate), value)
