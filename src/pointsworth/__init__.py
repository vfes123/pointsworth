"""Work out whether a trip is better booked with points or cash."""

from .core import Comparison, breakeven_cash, cents_per_point, compare

__all__ = ["Comparison", "breakeven_cash", "cents_per_point", "compare"]
__version__ = "0.1.0"
