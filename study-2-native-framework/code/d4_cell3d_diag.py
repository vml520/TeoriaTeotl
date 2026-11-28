#!/usr/bin/env python3
"""D4 route 6, diagnostics (post hoc, not verdicts).

D1 -- the space reading: for each detector and direction, the pulse's SHAPE similarity with the vacuum (normalised correlation at the best
      lag) and an independent arrival estimate (energy centroid). A static medium must give the same shell index inbound and outbound.
D2 -- the time reading: the settled background's clock rate at r = 5, 60 and 300 in successive 800-tick windows (80,000-96,000), and the
      4,000-tick averages: a steady slowing, or a snapshot of an oscillation?
Imports d4_cell3d (unchanged). Runtime: about a minute.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d4_cell3d as c  # noqa: E402

print("D1 -- the space reading, U0 = 0.5\n")
sv, _ = c.experiment(0.0); ss, _ = c.experiment(0.5)
for j, R in enumerate(c.DETS):
    for inbound in (True, False):
        lo, hi = c.window(R, inbound)
        a, b = ss[lo:hi, j], sv[lo:hi, j]
        L = c.lag(a, b); Li = int(round(L))
        aa = a[max(0, Li):len(a) + min(0, Li)]; bb = b[max(0, -Li):len(b) - max(0, Li)]
        sim = float(np.sum(aa * bb) / np.sqrt(np.sum(aa ** 2) * np.sum(bb ** 2)))
        dcen = c.centroid(ss[:, j], lo, hi) - c.centroid(sv[:, j], lo, hi)
        amp = float(np.abs(a).max() / np.abs(b).max())
        print(f"   r = {int(R):3d} {'inbound ' if inbound else 'outbound'}: lag {L:+.4f}, centroid delay {dcen:+.4f}, shape similarity {sim:.5f}, "
              f"amplitude ratio {amp:.4f}")

print("\nD2 -- the time reading, U0 = 0.5: background clock rate change (vs vacuum) in successive windows\n")
w = 0.5 * c.d.EPS ** 2 * 0.5 * (1 - np.tanh((c.r - c.d.R_SRC) / 2.0))
up = c.r * c.d.A0 * np.exp(-1j * c.d.W0); u = c.r * c.d.A0 + 0j
for n in range(c.T_SETTLE):
    u, up = c.step(u, up, n, w * min(1.0, n / c.d.T_ON)), u
idx = [c.di[R] for R in (5.0, 60.0, 300.0)]
acc = np.zeros(3); k4 = np.zeros(3); rows = []
for k in range(16000):
    n = c.T_SETTLE + k
    un = c.step(u, up, n, w)
    inc = np.angle(un[idx] * np.conj(u[idx])); acc += inc; k4 += inc
    up, u = u, un
    if (k + 1) % 800 == 0:
        rows.append(acc / 800 / c.d.W0 - 1); acc[:] = 0
    if (k + 1) % 4000 == 0:
        print(f"   4,000-tick window ending {n + 1}: r = 5 / 60 / 300: " + " / ".join(f"{v:+.2e}" for v in k4 / 4000 / c.d.W0 - 1)); k4[:] = 0
rows = np.array(rows)
print("\n   800-tick windows, r = 5: " + ", ".join(f"{v:+.1e}" for v in rows[:, 0]))
print(f"   sign changes at r = 5 across the 20 windows: {int(np.sum(np.diff(np.sign(rows[:, 0])) != 0))}; mean {rows[:, 0].mean():+.2e}, "
      f"sd {rows[:, 0].std():.2e}")
