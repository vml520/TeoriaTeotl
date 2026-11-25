#!/usr/bin/env python3
"""D3, route 36 -- the present form (A3R) with its own coupling: the untwisted clock at the vacuum's own weight f.

Pre-registration: ../preregs/D3_route36_prereg.md (registered 2026-11-25, before this script; runs alongside route 35).
Usage: python3 d3_present.py 36f | 36t | 36w | 36r      (G0 f across couplings | G1 trap | G2 count vs wander | G3 random start)
Imports d3_frames2 (route 27's classification), d3_frames4 (measures) and d3_frames5 (route 33's moving-axis runner), unchanged.
Runtime: 5-40 minutes per part.

RUN NOTE (2026-11-25, after the runs of record; code unchanged since the pre-run smoke test):
  VERDICT: THE PRESENT FORM GIVES THREE (at its own f). G1: one cloud 8/8 (no trap). G2: manipulation passes, k = 3 at zero wander
    (mechanism readout PARTIAL: rho x4.6 < 5, k = 4 at full wander). G3: from random starts, settling onto a common precession axis makes
    the population still (wander 0.001 / 0.006) and k = 3 at both sigma.
  G0: where the vacuum has a direction, f = 0.32-0.44 (< 1/2 everywhere). BUT at 6 of 12 coupling points (lam <= 0.1 at every mu4, and
    (0.2, 0.45)) f = 0 EXACTLY: Psi is proportional to the identity (equal singular values, confirmed by a direct re-minimisation), so
    the vacuum is the CIRCLE ALONE -- the present form's S1 x S2 exists only in part of the coupling range scanned.
"""
import os
import sys

import numpy as np
from scipy.optimize import minimize as spmin

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d3_frames2 as d2  # noqa: E402
import d3_frames4 as d4  # noqa: E402
import d3_frames5 as d5  # noqa: E402

F_OWN = 0.359
N = 120


# ------------------------------------------------------------------------------------------------ G0: A3R's vacuum (a3a_run.py's potential)
B_A, SG_A = 1.0, 0.25
dg = lambda M: np.conj(np.swapaxes(M, -1, -2))
mm = lambda A, B: np.einsum("...ij,...jk->...ik", A, B)
tr = lambda A: np.trace(A, axis1=-2, axis2=-1)


def V_A3R(P, lam, mu4):
    A = mm(P, dg(P)); A = 0.5 * (A + dg(A))
    T = np.real(tr(A)); D = np.clip(np.real(np.linalg.det(A)), 0, None)
    m2 = 1.0 - 2 * mu4
    vamp = 0.5 * m2 * T - B_A * (T * T - 2 * D) + SG_A * (T ** 3 - 3 * T * D) + lam * T * T
    return vamp + mu4 * (np.real(tr(mm(dg(P), P))) - 0.5 * np.abs(tr(P)) ** 2)


def vacuum_f(lam, mu4, starts=20, seed=0):
    rng = np.random.default_rng(seed)
    v2m = lambda x: (np.asarray(x, float)[:4] + 1j * np.asarray(x, float)[4:]).reshape(2, 2)
    f = lambda x: float(V_A3R(v2m(x), lam, mu4)); best = (1e99, None)
    for _ in range(starts):
        r = spmin(f, rng.standard_normal(8) * 1.3, method="L-BFGS-B", options=dict(maxiter=6000))
        r = spmin(f, r.x, method="Nelder-Mead", options=dict(maxiter=9000, xatol=1e-12, fatol=1e-15))
        if r.fun < best[0]:
            best = (float(r.fun), v2m(r.x))
    P = best[1]
    return best[0], 1 - abs(np.trace(P)) ** 2 / (2 * np.real(np.trace(P.conj().T @ P)))


def g0():
    print("G0  A3R's direction weight f = 1 - |Tr Psi|^2 / (2 Tr Psi^+ Psi) across the couplings\n")
    _, fc = vacuum_f(0.20, 0.30)
    ok = abs(fc - 0.359) <= 0.002
    print(f"   control (lam, mu4) = (0.20, 0.30): f = {fc:.4f} (must be 0.359 +- 0.002) -> {'PASSES' if ok else 'FAILS -- nothing below is read'}\n")
    if not ok:
        return
    fs = []
    for mu4 in (0.15, 0.30, 0.45):
        row = []
        for lam in (0.0, 0.1, 0.2, 0.3):
            v, f = vacuum_f(lam, mu4); row.append(f); fs.append(f)
        print(f"   mu4 = {mu4:.2f}: " + ", ".join(f"lam {lam:.1f}: f = {x:.4f}" for lam, x in zip((0.0, 0.1, 0.2, 0.3), row)))
    print(f"\nRESULT G0: f ranges {min(fs):.4f} - {max(fs):.4f}; f < 1/2 everywhere scanned: {'YES' if max(fs) < 0.5 else 'NO'}")


# ------------------------------------------------------------------------------------------------ G1: the trap at the own f
def g1():
    f = F_OWN; J = 0.1; z1, z3 = np.zeros(N), np.zeros((N, 3)); counts = {"one cloud": 0, "double flip": 0, "other": 0}; others = []
    print(f"G1  the trap at f = {f}: 8 random starts, sigma = 0.02, 40,000 ticks (route 27's G3 classification)\n")
    for k in range(8):
        rng = np.random.default_rng(5100 + k)
        a = rng.uniform(0, 2 * np.pi, N); n = d2.unit(rng.standard_normal((N, 3)))
        acc = np.zeros((N, N)); c = 0
        for t in range(40000):
            a, n = d2.step_ss(a, n, z1, z3, J, 0.02, rng, f)
            if t >= 30000 and t % 10 == 0:
                acc += d2.inst_O(a, n, f); c += 1
        Oav = acc / c; gs = d2.groups(Oav); _, cons = d2.flip_stats(a, n)
        if len(gs[0]) >= 0.9 * N:
            counts["one cloud"] += 1
        elif (len(gs) >= 2 and len(gs[1]) >= 0.1 * N and len(gs[0]) + len(gs[1]) >= 0.9 * N
              and abs(Oav[np.ix_(gs[0], gs[1])].mean() - (2 * f - 1)) <= 0.1 and cons >= 0.5):
            counts["double flip"] += 1
        else:
            counts["other"] += 1; others.append([len(x) for x in gs[:4]])
    print("   " + ", ".join(f"{k} {v}" for k, v in counts.items()) + (f"; other group sizes {others}" if others else ""))
    print(f"\nRESULT G1: one cloud in {counts['one cloud']} of 8 -> {'meets' if counts['one cloud'] >= 7 else 'does NOT meet'} the >= 7 condition")


# ------------------------------------------------------------------------------------------------ G2: count vs wander (route 33u at the own f)
def g2():
    J = 0.1; sig = 0.02; dd = 3
    base = np.random.default_rng(5200); seed = 5300
    X = np.c_[d4.demean(base.uniform(-0.02, 0.02, N)), d4.demean(d4.ball(N, 3, 0.02, base))]; Z = np.zeros_like(X)
    run = lambda b, r: d5.run_ss_m(r[:, 0], r[:, 1:], b, J, sig, np.random.default_rng(seed), f=F_OWN)
    print(f"G2  count against wander at f = {F_OWN}: route 33u's protocol (moving turning axis), R = 0.02, sigma = 0.02\n")
    rows = []
    for beta in d5.BETAS:
        Of, _ = run(beta, Z); floor = d4.embed(Of)[0][0]; pre = d4.one_cloud(Of)
        O, wander = run(beta, X)
        k, frac = d4.measure_k(O, floor, X); eh, rho, rel = d4.rho_of(O, floor, X, dd)
        kk = k if (pre and frac >= 0.8) else None; rows.append((beta, kk, rho, rel, wander))
        print(f"   beta = {beta:4.0f}: measured wander {wander:.3f}; floor {floor:.4f} (one cloud {'yes' if pre else 'NO'}); "
              f"mean overlap {np.mean(O):.3f}; explained {frac:.3f}; k = {kk}; e_4 = {rel:.2f} x floor; rho = {rho:.4f}")
    wd = [r[4] for r in rows]
    manip = wd[0] <= 0.05 and wd[3] >= 0.5 and all(wd[i + 1] >= wd[i] for i in range(3))
    k0 = rows[0][1]
    if not manip:
        print(f"\nRESULT G2: manipulation check FAILS (wander {', '.join(f'{x:.3f}' for x in wd)}) -> UNRESOLVED; k at beta = 0: {k0}")
        return
    lo = min(rows, key=lambda r: r[4]); hi = max(rows, key=lambda r: r[4]); g = hi[2] / lo[2]
    mech = "CONFIRMED" if (g >= 5 and hi[1] == dd + 1) else "REFUTED" if g < 2 else "PARTIAL"
    print(f"\nRESULT G2: manipulation passes; k at zero wander = {k0} (predicted 3); mechanism: rho x{g:.1f}, k at largest wander "
          f"{hi[1]} -> {mech}")


# ------------------------------------------------------------------------------------------------ G3: random start, settling onto a common precession axis
def run_ss_random(s, wv, J, sigma, rng, f, burn=20000, T=100000):
    m = len(s); c0s, c3s = 1 - f, f
    a = rng.uniform(0, 2 * np.pi, m); nv = d4.unit(rng.standard_normal((m, 3)))
    acc = np.zeros((m, m)); c = 0; ax = d4.Axis()
    for t in range(burn + T):
        a = a + 0.2 + s
        nv = d4.unit(d4.rodrigues(nv, wv))
        z = np.exp(1j * a)
        Cm = np.real(np.outer(z, np.conj(z))); Sm = np.imag(np.outer(np.conj(z), z)); A = c0s + c3s * (nv @ nv.T)
        a = a + (J / m) * np.sum(A * Sm, axis=1) + sigma * rng.standard_normal(m)
        g = (J / m) * c3s * (Cm @ nv); g -= (g * nv).sum(1)[:, None] * nv
        xi = sigma * rng.standard_normal((m, 3)); xi -= (xi * nv).sum(1)[:, None] * nv
        nv = d4.unit(nv + g + xi)
        if t >= burn and (t - burn) % 4 == 0:
            z = np.exp(1j * a)
            acc += np.real(np.outer(z, np.conj(z))) * (c0s + c3s * (nv @ nv.T)); c += 1
        if t >= burn and (t - burn) % 100 == 0:
            ax.add(nv)
    return acc / c, ax.wander()


def g3():
    J = 0.1; com = np.array([0.0, 0.0, 0.2]); res = []
    print(f"G3  random start at f = {F_OWN}, R = 0.02 (means removed), common precession 0.2 about z\n")
    for i, sig in enumerate((0.02, 0.05)):
        sd = 5400 + i; base = np.random.default_rng(sd + 100)
        s, wv = d4.demean(base.uniform(-0.02, 0.02, N)), d4.demean(d4.ball(N, 3, 0.02, base)); X = np.c_[s, wv]
        Of, _ = run_ss_random(np.zeros(N), np.zeros((N, 3)) + com, J, sig, np.random.default_rng(sd), F_OWN)
        floor = d4.embed(Of)[0][0]; pre = d4.one_cloud(Of)
        O, wander = run_ss_random(s, wv + com, J, sig, np.random.default_rng(sd), F_OWN)
        k, frac = d4.measure_k(O, floor, X); eh, rho, rel = d4.rho_of(O, floor, X, 3)
        locks = pre and frac >= 0.8; still = wander <= 0.05
        res.append((locks, still, k))
        print(f"   sigma = {sig}: floor {floor:.4f} (one cloud {'yes' if pre else 'NO'}); mean overlap {np.mean(O):.3f}; explained {frac:.3f}; "
              f"wander {wander:.3f}; k = {k}; rate-driven eigenvalues " + ", ".join(f"{x:.3g}" for x in eh) + f"; e_4 = {rel:.2f} x floor")
    good = all(lk and st and k == 3 for lk, st, k in res)
    bad = any(lk and st and k != 3 for lk, st, k in res)
    print(f"\nRESULT G3: {'k = 3, locked and still, at both sigma' if good else 'k != 3 at a locked, still setting' if bad else 'not locked and still at every sigma'}")


if __name__ == "__main__":
    arg = sys.argv[1]
    print(f"D3 route {arg}.  Prereg: preregs/D3_route36_prereg.md\n")
    {"36f": g0, "36t": g1, "36w": g2, "36r": g3}[arg]()
