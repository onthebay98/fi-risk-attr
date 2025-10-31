# src/fi_risk/core/curves/zero_curve.py
from __future__ import annotations
from dataclasses import dataclass
from typing import List, Tuple

from .curve import Curve

@dataclass(frozen=True)
class ZeroCurve(Curve):
    """
    Piecewise-linear zero curve (continuous compounding).
    nodes: list of (t_years, z_cc) sorted by t (t > 0, z in decimal e.g., 0.03 for 3%).
    """
    nodes: List[Tuple[float, float]]

    def __post_init__(self):
        if not self.nodes:
            raise ValueError("ZeroCurve requires at least one node")
        object.__setattr__(self, "nodes", sorted(self.nodes, key=lambda x: x[0]))
        if self.nodes[0][0] <= 0:
            raise ValueError("Maturities must be > 0 years")

    def zero_rate(self, t: float) -> float:
        if t <= 0:
            # instantaneous; use first node’s rate
            return self.nodes[0][1]

        # flat extrapolate on both ends; linear interpolate in between
        # left
        if t <= self.nodes[0][0]:
            return self.nodes[0][1]
        # right
        if t >= self.nodes[-1][0]:
            return self.nodes[-1][1]

        # in-between: linear interpolation
        # find bracketing nodes
        nodes = self.nodes
        for i in range(1, len(nodes)):
            t0, z0 = nodes[i - 1]
            t1, z1 = nodes[i]
            if t0 <= t <= t1:
                w = (t - t0) / (t1 - t0)
                return z0 + w * (z1 - z0)

        # should never reach here
        return nodes[-1][1]
