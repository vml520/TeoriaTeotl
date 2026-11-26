#!/usr/bin/env python3
"""The A3 check -- for which couplings is each selector's vacuum three-dimensional, and where does its shape change?

Pre-registration: ../preregs/A3_prereg.md (registered 2026-11-25, before this script).
Usage: python3 a3_check.py ctl | R15 | R30 | R45 | A15 | A30 | A45     (controls | selector A3R or A3A at mu4 = 0.15/0.30/0.45)
Potential: a3a_run.py's V_amp (b = 1.0, sigma_A = 0.25) + the selector; vacuum = best of 20 starts; dimension = Hessian zero modes
(central differences, step 2e-4, |eigenvalue| < 1e-5 x the largest), as in the record's study of the present selector.
Standalone. Runtime: 10-30 minutes per part.

RUN NOTE (2026-11-26, after the runs of record; code unchanged since the smoke test):
  Controls ALL PASS (C1 5, C2 1, C3 3 with f = 0.3594, C4 3 with |Tr|, |det| ~1e-8).
  A3R: circle below lam_R = 0.1289 / 0.1742 / 0.2227 (mu4 = 0.15 / 0.30 / 0.45), S1 x S2 above -- P1 holds in the broken phase.
  A3A: three zero modes for lam <= 0.25 at every mu4; shape e^{ia} n.sigma below lam_A = 0.0852 +- 0.0008 and SO(3) above, IDENTICAL
    for all three mu4 (vacuum energies equal to 1e-6) -- P3 PASSES.
  ⚠ LABEL GAP: at A3R (lam 0.40, mu4 0.15) and A3A (lam 0.30, 0.40, every mu4) the lowest-energy state is Psi = 0 (V = 0, singular
    values 0, ZERO zero modes): no broken phase, no vacuum clock. The shape labels did not include Psi = 0 and printed "S1 x S2" /
    "SO(3)" there, so the bisection missed this upper edge. P1 fails at that one point and P2 fails at 6 of 24 for this reason.
    The upper edges were then located post hoc in a3_check_edges.py.
"""
import sys

import numpy as np
from scipy.optimize import minimize as spmin

B_A, SG_A = 1.0, 0.25
LAMS = (0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40)
dg = lambda M: np.conj(np.swapaxes(M, -1, -2))
mm = lambda A, B: np.einsum("...ij,...jk->...ik", A, B)
tr = lambda A: np.trace(A, axis1=-2, axis2=-1)
v2m = lambda x: (np.asarray(x, float)[:4] + 1j * np.asarray(x, float)[4:]).reshape(2, 2)
m2v = lambda P: np.concatenate([np.real(P).ravel(), np.imag(P).ravel()])


def V(P, sel, lam, mu4):
    A = mm(P, dg(P)); A = 0.5 * (A + dg(A))
    T = np.real(tr(A)); D = np.clip(np.real(np.linalg.det(A)), 0, None)
    m2 = 1.0 - 2 * mu4 if sel == "A3R" else 1.0
    v = 0.5 * m2 * T - B_A * (T * T - 2 * D) + SG_A * (T ** 3 - 3 * T * D) + lam * T * T
    if sel == "A3R":
        v = v + mu4 * (np.real(tr(mm(dg(P), P))) - 0.5 * np.abs(tr(P)) ** 2)
    elif sel == "A3A":
        v = v + 0.5 * mu4 * np.abs(tr(P)) ** 2
    return v


def vacuum(sel, lam, mu4, starts=20, seed=0):
    rng = np.random.default_rng(seed)
    f = lambda x: float(V(v2m(x), sel, lam, mu4)); best = (1e99, None)
    for _ in range(starts):
        r = spmin(f, rng.standard_normal(8) * 1.3, method="L-BFGS-B", options=dict(maxiter=6000))
        r = spmin(f, r.x, method="Nelder-Mead", options=dict(maxiter=9000, xatol=1e-12, fatol=1e-15))
        if r.fun < best[0]:
            best = (float(r.fun), v2m(r.x))
    return best


def zero_modes(P0, sel, lam, mu4, e=2e-4):
    f = lambda x: float(V(v2m(x), sel, lam, mu4)); x0 = m2v(P0); H = np.zeros((8, 8))
    for i in range(8):
        for j in range(8):
            ei = np.eye(8)[i] * e; ej = np.eye(8)[j] * e
            H[i, j] = (f(x0 + ei + ej) - f(x0 + ei - ej) - f(x0 - ei + ej) + f(x0 - ei - ej)) / (4 * e * e)
    ev = np.linalg.eigvalsh(0.5 * (H + H.T))
    return int((np.abs(ev) < 1e-5 * np.abs(ev).max()).sum())


def shape(P, sel):
    s = np.linalg.svd(P, compute_uv=False); trP = abs(np.trace(P)); det = abs(np.linalg.det(P))
    f = 1 - trP ** 2 / (2 * np.real(np.trace(P.conj().T @ P)))
    if sel == "A3R":
        lab = "S1 x S2" if f > 1e-4 else "circle"
    else:
        lab = "SO(3)" if det < 1e-6 else "e^{ia} n.sigma" if abs(s[0] - s[1]) < 1e-6 else "other"
    return lab, s, trP, det, f


def describe(sel, lam, mu4):
    v, P = vacuum(sel, lam, mu4)
    n = zero_modes(P, sel, lam, mu4); lab, s, trP, det, f = shape(P, sel)
    return v, n, lab, s, trP, det, f


def controls():
    print("CONTROLS (decided first; if any fails, nothing is read)\n")
    ok = True
    v, n, lab, s, trP, det, f = describe("amp", 0.20, 0.0)
    c = n == 5; ok &= c; print(f"   C1 no selector (lam 0.20): {n} zero modes (must be 5) -> {'pass' if c else 'FAIL'}")
    v, n, lab, s, trP, det, f = describe("A3R", 0.0, 0.30)
    c = n == 1; ok &= c; print(f"   C2 A3R (0, 0.30): {n} zero modes (must be 1) -> {'pass' if c else 'FAIL'}")
    v, n, lab, s, trP, det, f = describe("A3R", 0.20, 0.30)
    c = n == 3 and abs(f - 0.359) <= 0.002; ok &= c
    print(f"   C3 A3R (0.20, 0.30): {n} zero modes, f = {f:.4f} (must be 3 and 0.359 +- 0.002) -> {'pass' if c else 'FAIL'}")
    v, n, lab, s, trP, det, f = describe("A3A", 0.20, 0.30)
    c = n == 3 and trP < 1e-6 and det < 1e-6; ok &= c
    print(f"   C4 A3A (0.20, 0.30): {n} zero modes, |Tr| {trP:.1e}, |det| {det:.1e} (must be 3, < 1e-6) -> {'pass' if c else 'FAIL'}")
    print(f"\nRESULT controls: {'ALL PASS' if ok else 'A CONTROL FAILS -- the harness is wrong; nothing from the map is read'}")


def scan(sel, mu4):
    print(f"MAP  selector {sel}, mu4 = {mu4}\n")
    labs = []
    for lam in LAMS:
        v, n, lab, s, trP, det, f = describe(sel, lam, mu4); labs.append(lab)
        print(f"   lam {lam:.2f}: V_min {v:+.6f}; zero modes {n}; shape {lab}; singular values {s[0]:.5f}, {s[1]:.5f}; "
              f"|Tr| {trP:.2e}; |det| {det:.2e}; f {f:.4f}")
    changes = [(LAMS[i], LAMS[i + 1]) for i in range(len(LAMS) - 1) if labs[i] != labs[i + 1]]
    print(f"\n   shape changes between grid points: {changes if changes else 'none'}")
    for lo, hi in changes:
        llo = shape(vacuum(sel, lo, mu4)[1], sel)[0]
        a, b = lo, hi
        while b - a > 0.003:
            mid = 0.5 * (a + b)
            if shape(vacuum(sel, mid, mu4)[1], sel)[0] == llo:
                a = mid
            else:
                b = mid
        print(f"   boundary between {lo:.2f} and {hi:.2f}: lam = {0.5 * (a + b):.4f} +- {0.5 * (b - a):.4f}")
    print(f"\nRESULT {sel} mu4 = {mu4}: shapes by lam " + ", ".join(f"{l:.2f}:{x}" for l, x in zip(LAMS, labs)))


if __name__ == "__main__":
    arg = sys.argv[1]
    print(f"The A3 check, part {arg}.  Prereg: preregs/A3_prereg.md\n")
    if arg == "ctl":
        controls()
    else:
        scan("A3R" if arg[0] == "R" else "A3A", int(arg[1:]) / 100)
