#!/usr/bin/env python3
"""D4 route 1, diagnostic (post hoc, not a verdict): is the rate dilation steady or a transient?

Runs d4_rate's U0 = 0.5 case for 80,000 ticks and reports omega(r)/omega0 - 1 in successive 4,000-tick windows at r = 10 (inside),
40, 100, 200 and 400, plus the excess turning inside the well (the integral of |psi|^2 - x0 over r < 30). A steady state cannot hold a
rate difference (the phase difference would wind without limit), so a dilation that decays in time is a transient (filling).
Imports d4_rate (unchanged). Runtime: about 15 seconds.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d4_rate as d  # noqa: E402

r = d.r; U0 = 0.5; T = 80000; WIN = 4000
w = 0.5 * (1 - np.tanh((r - d.R_SRC) / 2.0))
u_prev = r * d.A0 * np.exp(-1j * d.W0); u = r * d.A0 + 0j
acc = np.zeros_like(r); c = 0
idx = [int(np.argmin(abs(r - x))) for x in (10, 40, 100, 200, 400)]
print("window end | dw/w0 at r = 10 (inside), 40, 100, 200, 400 | excess |psi|^2 inside r < 30")
for n in range(T):
    s = min(1.0, n / d.T_ON); psi = u / r
    lap = np.empty_like(u)
    lap[1:-1] = (u[2:] - 2 * u[1:-1] + u[:-2]) / d.DR ** 2
    lap[0] = (u[1] - 2 * u[0]) / d.DR ** 2
    lap[-1] = (r[-1] * d.A0 * np.exp(1j * d.W0 * n) - 2 * u[-1] + u[-2]) / d.DR ** 2
    u_new = 2 * u - u_prev + lap - (d.Vp(np.abs(psi) ** 2) - U0 * d.EPS ** 2 * s * w) * u
    u_new -= d.gam * (u_new - r * d.A0 * np.exp(1j * d.W0 * (n + 1)))
    acc += np.angle(u_new * np.conj(u)); c += 1
    u_prev, u = u, u_new
    if (n + 1) % WIN == 0:
        dw = acc / c / d.W0 - 1; acc[:] = 0; c = 0
        ex = float(np.sum(((np.abs(u / r) ** 2 - d.X0) * 4 * np.pi * r ** 2 * d.DR)[r < 30]))
        if (n + 1) in (4000, 8000, 12000, 20000, 32000, 48000, 64000, 80000):
            print(f"{n + 1:10d} | " + "  ".join(f"{dw[i]:+.3e}" for i in idx) + f" | {ex:.4f}")
