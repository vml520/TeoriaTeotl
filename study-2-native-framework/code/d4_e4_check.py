#!/usr/bin/env python3
"""D4, a check (not a route): the four-derivative term E4 = integral |[L_i, L_j]|^2 is blind to the clock's turning.

For the present form's vacuum shape Psi = e^{i alpha}(c0 1 + c3 n.sigma), let the phase alpha(x, t) (the turning, time included), and the
amplitudes c0(x), c3(x), vary freely in space and time with the direction n FIXED: every L_mu = Psi^{-1} d_mu Psi then lies in
span{1, n.sigma}, so all commutators vanish and the turning cannot enter E4. Control: let n vary in space as well -> nonzero.
Standalone. Runtime: seconds.
"""
import numpy as np

S = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
I2 = np.eye(2)
rng = np.random.default_rng(7)
N = 24; h = 0.05
g = np.linspace(0, 1, N)
X, Y, Z, Tt = np.meshgrid(g, g, g, np.array([0.0, h, 2 * h]), indexing="ij")


def smooth(scale):
    k = rng.standard_normal(4) * 3
    return scale * (np.sin(k[0] * X + 1) * np.cos(k[1] * Y + 2) + np.sin(k[2] * Z + k[3] * Tt))


def field(vary_n):
    alpha = 0.02 * Tt / h * 10 + smooth(2.0)                  # the turning in time, plus a spatial phase pattern
    c0 = 0.786 + 0.08 * smooth(1.0); c3 = 0.40 + 0.08 * smooth(1.0)      # ranges never meet (c0 != c3), so Psi stays invertible
    if vary_n:
        th = 1.0 + smooth(0.6); ph = smooth(2.0)
        n = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], -1)
    else:
        n = np.broadcast_to(np.array([0.3, -0.5, 0.812]) / np.linalg.norm([0.3, -0.5, 0.812]), X.shape + (3,))
    ns = sum(n[..., a, None, None] * S[a] for a in range(3))
    return np.exp(1j * alpha)[..., None, None] * (c0[..., None, None] * I2 + c3[..., None, None] * ns)


def max_comm(P):
    Pi = np.linalg.inv(P[2:-2, 2:-2, 2:-2, 1])
    D = [(P[3:-1, 2:-2, 2:-2, 1] - P[1:-3, 2:-2, 2:-2, 1]) / (2 * h * (g[1] - g[0]) / h),
         (P[2:-2, 3:-1, 2:-2, 1] - P[2:-2, 1:-3, 2:-2, 1]) / (2 * (g[1] - g[0])),
         (P[2:-2, 2:-2, 3:-1, 1] - P[2:-2, 2:-2, 1:-3, 1]) / (2 * (g[1] - g[0])),
         (P[2:-2, 2:-2, 2:-2, 2] - P[2:-2, 2:-2, 2:-2, 0]) / (2 * h)]
    L = [Pi @ Dm for Dm in D]
    worst = 0.0
    for a in range(4):
        for b in range(a + 1, 4):
            C = L[a] @ L[b] - L[b] @ L[a]
            worst = max(worst, float(np.abs(C).max()))
    return worst, float(max(np.abs(Lm).max() for Lm in L))


w0, s0 = max_comm(field(False))
w1, s1 = max_comm(field(True))
print("E4 blindness check (a check, not a route)\n")
print(f"direction n FIXED, phase (turning, time included) and amplitudes varying: max |[L_mu, L_nu]| = {w0:.2e} (scale of L: {s0:.2e})")
print(f"CONTROL, direction n varying in space too:                              max |[L_mu, L_nu]| = {w1:.2e} (scale of L: {s1:.2e})")
print(f"\n-> {'the turning cannot enter E4: its commutators vanish to roundoff, while the control fires' if (w0 < 1e-10 * max(s0, 1) and w1 > 1e-3) else 'CHECK FAILS'}")
