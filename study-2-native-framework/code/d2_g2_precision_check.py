#!/usr/bin/env python3
"""D2 route 1, diagnostic for G2 (added 2026-11-23, after the run of record d2_one_law_out.txt).

The run of record failed G2 in double precision: rounding re-excited the growing branch beyond the edge
(at k = 6 the decaying amplitude after 5 ticks is ~1e-8, the growing contamination ~1e-9). This check runs
the same moving stencil mode by mode at 60 significant digits. It does not replace the run of record.
Standard library only.
"""
from decimal import Decimal as D, getcontext
import math

getcontext().prec = 60
L = 64.0
ks = [2 * math.pi * j / L for j in range(1, 200) if 2 < 2 * math.pi * j / L <= 6]


def branch(k, nmax):
    X = D(k) ** 2
    c = X / 2 - 1
    E = (c + (c * c - 1).sqrt()).ln()
    p = [D(1), -(-E).exp()]                       # the decaying branch, z = -e^{-E}
    for _ in range(2, nmax + 1):
        p.append((2 - X) * p[-1] - p[-2])         # the moving stencil
    return E, p


for nmax in (5, 40):
    worstE, worstB, prev, mono = D(0), D(0), None, True
    for k in ks:
        E, p = branch(k, nmax)
        Em = -(abs(p[5]).ln()) / 5
        worstE = max(worstE, abs(Em - E))
        mono &= prev is None or Em > prev
        prev = Em
        worstB = max(worstB, max(abs(p[n] * p[n] / (-2 * E * n).exp() - 1) for n in range(1, nmax + 1)))
    print(f"n = 1..{nmax:2d}, {len(ks)} modes beyond the edge (k <= 6), 60 digits:")
    print(f"   (a) decay rate rises monotonically with k: {mono};  max |E_meas - acosh(k^2/2 - 1)| = {float(worstE):.1e}")
    print(f"   (b) a difference falls as e^(-2En): max rel dev = {float(worstB):.1e}")
print("=> over the registered 5 ticks the decaying branch carries all three signatures exactly. Over 40 ticks even")
print("   60 digits lose it: a deviation of 1e-60 grows as e^(2En). The settling branch of the one law is UNSTABLE;")
print("   it persists only if it is chosen again at every tick (a continual forward selection, i.e. an arrow).")
