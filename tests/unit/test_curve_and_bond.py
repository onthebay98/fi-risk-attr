# tests/unit/test_curve_and_bond.py
from datetime import date
import math

from fi_risk.core.curves.zero_curve import ZeroCurve
from fi_risk.core.pricing.bond import Bond

def test_price_flat_5pct_curve_two_year_5pct_coupon():
    curve = ZeroCurve(nodes=[(0.5, 0.05), (5.0, 0.05)])

    issue = date(2023, 1, 1)
    maturity = date(2025, 1, 1)
    settle = date(2024, 1, 1)  # coupon on settle date is excluded

    bond = Bond(issue=issue, maturity=maturity, coupon=0.05, freq=1, face=100.0)
    px = bond.price(curve, settle)

    expected = 105.0 * math.exp(-0.05 * ( (date(2025,1,1) - date(2024,1,1)).days / 365.0 ))
    assert abs(px - expected) < 1e-9
