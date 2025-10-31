# src/fi_risk/core/curves/curve.py
from __future__ import annotations
from abc import ABC, abstractmethod

class Curve(ABC):
    """Interface for discount/zero curves. Time (t) is in years."""

    @abstractmethod
    def zero_rate(self, t: float) -> float:
        """Continuously-compounded zero rate for maturity t (in years).
        
        The zero rate - also called the spot rate — is the interest rate earned on an investment
            that starts today and matures at time t with no intermediate payments (coupons).

        So, z(t) represents the average annual rate over that time horizon.
        """
        ...

    def discount_factor(self, t: float) -> float:
        """DF(t) under continuous compounding: exp(-z(t) * t).
        
        The discount factor DF(t) is the present value of $1 received at time t.
        It's how much $1 in the future is worth today.

        It depends on z(t) because interest rates change over time - and z(t) captures that change.
        """
        import math
        z = self.zero_rate(t)
        return math.exp(-z * t)
