#!/usr/bin/env python3
"""The A3 check, post hoc (not a verdict): the UPPER edge of the broken phase, where the lowest-energy state becomes Psi = 0
(no vacuum manifold, no clock) -- a case the prereg's shape labels did not include -- plus analytic cross-checks for A3A.

Usage: python3 a3_check_edges.py R15 | R30 | R45 | A30 | analytic
Imports a3_check (unchanged). Bisection on "the vacuum is Psi = 0" (largest singular value < 1e-6). Runtime: a few minutes per part.
"""
import os
import sys

import numpy as np
from scipy.optimize import minimize_scalar

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a3_check as a  # noqa: E402


def is_zero(sel, lam, mu4):
    return np.linalg.svd(a.vacuum(sel, lam, mu4)[1], compute_uv=False)[0] < 1e-6


def edge(sel, mu4, lo, hi):
    if is_zero(sel, lo, mu4) or not is_zero(sel, hi, mu4):
        return None
    while hi - lo > 0.002:
        mid = 0.5 * (lo + hi)
        if is_zero(sel, mid, mu4):
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi), 0.5 * (hi - lo)


def analytic():
    # A3A's two penalty-free families: rank 1 (x = s^2, D = 0) and equal singular values (T = 2x, D = x^2), with m^2 = 1
    V1 = lambda x, lam: 0.5 * x - (a.B_A - lam) * x ** 2 + a.SG_A * x ** 3
    Veq = lambda x, lam: x - (2 * a.B_A - 4 * lam) * x ** 2 + 2 * a.SG_A * x ** 3
    mn = lambda F, lam: min(0.0, minimize_scalar(lambda x: F(x, lam), bounds=(1e-9, 10), method="bounded").fun)
    print("analytic cross-checks for A3A (b = 1, sigma_A = 0.25, m^2 = 1):")
    print(f"   upper edge: the rank-1 state's energy drops below zero only if (1 - lam)^2 > 1/2, i.e. lam < 1 - 1/sqrt(2) = {1 - 1/np.sqrt(2):.4f}")
    lo, hi = 0.0, 0.25
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        (lo, hi) = (mid, hi) if mn(Veq, mid) < mn(V1, mid) else (lo, mid)
    print(f"   lower edge (where rank 1 overtakes equal singular values): lam = {0.5 * (lo + hi):.4f}  (measured 0.0852 +- 0.0008)")
    print(f"   identity behind the tidy energies: V_eq(lam) = 2 V_1(2 lam) exactly; e.g. min V_eq(0.05) = {mn(Veq, 0.05):.6f}, "
          f"2 min V_1(0.10) = {2 * mn(V1, 0.10):.6f}")


if __name__ == "__main__":
    arg = sys.argv[1]
    print(f"The A3 check, post hoc upper edges, part {arg}\n")
    if arg == "analytic":
        analytic()
    else:
        sel = "A3R" if arg[0] == "R" else "A3A"; mu4 = int(arg[1:]) / 100
        lo, hi = (0.25, 0.35) if sel == "A3A" else (0.30, 1.50)
        r = edge(sel, mu4, lo, hi)
        print(f"{sel} mu4 = {mu4}: upper edge of the broken phase " + (f"lam = {r[0]:.4f} +- {r[1]:.4f}" if r else f"not bracketed in [{lo}, {hi}]"))
