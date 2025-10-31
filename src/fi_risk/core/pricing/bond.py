# src/fi_risk/core/pricing/bond.py
from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from typing import List, Tuple

from ..curves.curve import Curve

# --- utilities ---

def yearfrac_Act365(start: date, end: date) -> float:
    return (end - start).days / 365.0

def add_months(d: date, months: int) -> date:
    # simple month adder, good enough for prototyping (we can switch to dateutil later)
    y, m = divmod(d.month - 1 + months, 12)
    return date(d.year + y, m + 1, min(d.day, _last_day_of_month(d.year + y, m + 1)))

def _last_day_of_month(y: int, m: int) -> int:
    # naive last-day calculation
    from calendar import monthrange
    return monthrange(y, m)[1]

# --- domain model ---

@dataclass(frozen=True)
class Bond:
    """
    Simple fixed-coupon, bullet bond.
    Face: 100 by convention.
    coupon: annual coupon rate in decimal (e.g., 0.05 for 5%), paid at 'freq' times per year.
    """
    issue: date
    maturity: date
    coupon: float           # e.g., 0.05 = 5% annual
    freq: int               # payments per year (1, 2, 4)
    face: float = 100.0

    def cashflow_dates(self) -> List[date]:
        # Coupon dates from first period after issue up to maturity
        months = 12 // self.freq
        d = self.maturity
        dates = [d]
        while True:
            d = add_months(d, -months)
            if d <= self.issue:
                break
            dates.append(d)
        return sorted(dates)

    def cashflows(self, settle: date) -> List[Tuple[float, float]]:
        """
        Returns list of (t_years_from_settle, cashflow_amount).
        Excludes any cashflows on or before settle.
        """
        cpn = self.coupon * self.face / self.freq
        flows: List[Tuple[float, float]] = []
        for d in self.cashflow_dates():
            if d <= settle:
                continue
            amt = cpn
            if d == self.maturity:
                amt += self.face
            t = yearfrac_Act365(settle, d)
            flows.append((t, amt))
        return flows

    def price(self, curve: Curve, settle: date) -> float:
        """Present value of future cashflows under given discount curve."""
        pv = 0.0
        for t, cf in self.cashflows(settle):
            df = curve.discount_factor(t)
            pv += cf * df
        return pv
