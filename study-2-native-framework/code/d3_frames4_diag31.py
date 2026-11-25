#!/usr/bin/env python3
"""D3 route 31, diagnostics (post hoc, not verdicts) -- why the set wander did not take.

(1) The untwisted clock (route 31u's exact rates and seed, beta = 90): the angle between the population's mean direction and the
    common turning axis over time -- does the population swing its mean axis onto the turning axis?
(2) The native rigid body at beta = 0 (L = 0.2 z, synchronised start): its axis wander over 2,000 ticks without and with jitter.
Imports d3_frames4. Runtime: about two minutes.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d3_frames4 as d  # noqa: E402

N, J, sig = 120, 0.1, 0.02
e = d.axis(90.0)
base = np.random.default_rng(4300 + ord("u"))
s, wv = d.demean(base.uniform(-0.02, 0.02, N)), d.demean(d.ball(N, 3, 0.02, base))
rng = np.random.default_rng(4400 + ord("u"))
a = np.zeros(N); nv = np.tile([0.0, 0.0, 1.0], (N, 1)); W = wv + 0.2 * e
print("(1) untwisted clock, common precession 0.2 about x (beta = 90), synchronised start along z")
for t in range(30001):
    if t in (0, 100, 1000, 5000, 10000, 20000, 30000):
        nb = d.unit(nv.sum(0))
        print(f"   t = {t:6d}: angle between mean direction and turning axis {np.degrees(np.arccos(np.clip(abs(nb @ e), 0, 1))):6.2f} deg")
    a = a + 0.2 + s; nv = d.unit(d.rodrigues(nv, W))
    z = np.exp(1j * a); Cm = np.real(np.outer(z, np.conj(z))); Sm = np.imag(np.outer(np.conj(z), z)); A = 0.25 + 0.75 * (nv @ nv.T)
    a = a + (J / N) * np.sum(A * Sm, axis=1) + sig * rng.standard_normal(N)
    g = (J / N) * 0.75 * (Cm @ nv); g -= (g * nv).sum(1)[:, None] * nv
    xi = sig * rng.standard_normal((N, 3)); xi -= (xi * nv).sum(1)[:, None] * nv
    nv = d.unit(nv + g + xi)
print("\n(2) native rigid body, L = 0.2 z (beta = 0), synchronised start, 2,000 ticks")
d.BURN, d.T = 0, 2000
for sg in (0.0, 0.02):
    _, wnd = d.run_top(np.zeros((N, 3)), 0.2 * np.array([0.0, 0.0, 1.0]), J, sg, np.random.default_rng(1), "sync")
    print(f"   jitter {sg}: axis wander {wnd:.4f}")
