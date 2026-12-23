"""The command line tool."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from . import __version__
from .core import compare


def _number(text: str) -> float:
    """Read numbers the way people type them: 25000, 25,000, 25k or $320."""
    cleaned = text.strip().lower().replace(",", "").removeprefix("$")
    multiplier = 1
    if cleaned.endswith("k"):
        cleaned, multiplier = cleaned[:-1], 1000
    try:
        return float(cleaned) * multiplier
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not a number") from None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pointsworth",
        description="Should you book with points or cash?",
    )
    parser.add_argument("cash", type=_number, help="cash price in dollars, taxes included")
    parser.add_argument("points", type=_number, help="points the award costs (25000 or 25k)")
    parser.add_argument(
        "--value",
        type=_number,
        required=True,
        help="what one point is worth to you, in cents",
    )
    parser.add_argument(
        "--fees", type=_number, default=0.0, help="cash due on the award booking, in dollars"
    )
    parser.add_argument(
        "--earn",
        type=_number,
        default=0.0,
        help="points you would earn per dollar if you paid cash",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = compare(args.cash, args.points, args.value, args.fees, args.earn)
    except ValueError as error:
        parser.error(str(error))

    print(f"This award gets you {result.cpp:.2f} cents per point.")
    print(f"You value a point at {result.value:.2f} cents.")
    print(
        {
            "points": "Book with points.",
            "cash": "Pay cash and save your points.",
            "even": "It's an even trade.",
        }[result.verdict]
    )
    return 0
