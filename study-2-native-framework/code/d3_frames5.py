#!/usr/bin/env python3
"""D3, routes 33-34 -- a wander test whose setting holds (the turning axis itself moves); the native rigid body at a finer step.

Pre-registration: ../preregs/D3_routes33_34_prereg.md (registered 2026-11-25, before this script).
Usage: python3 d3_frames5.py 33s | 33u | 33p | 34
Measures: route 25's rate-driven dimension k and route 30's rho, from d3_frames4.py (imported, unchanged).
Runtime: 15-40 minutes per part.

RUN NOTE (2026-11-25, after the runs of record; code unchanged):
  Route 33: WANDER MECHANISM CONFIRMED. The manipulation check passes for all three clocks (wander set 0.002-0.036 at beta = 0 up to
    0.72-1.00 at beta = 90). rho grows 11.2x (s), 7.9x (u), 19.3x (p) and k = d + 1 at the largest wander. At zero wander the untwisted
    clock gives k = 3 (e_4 1.44 x floor) and the no-selector clock k = 5 (e_6 1.71 x floor) -- their vacuum dimensions.
  Route 34: by the registered rule AN INSTABILITY OF THE MOTION ITSELF (G2: wander 0.78 at m = 16 >= 0.5). But the gates split: WITHOUT
    jitter the growth is a discreteness effect (m = 1 and 4 grow to 1.57 / 1.55 rad; m = 16 and |L| = 0.05 stay at 0.004 rad); WITH jitter
    the wander stays large at the finest step (0.97 -> 0.78; 0.30 at |L| = 0.02). G3: THE THREE HOLDS AT THE FINEST STEP (still and moving).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d3_frames4 as d4  # noqa: E402

BURN, T = 20000, 100000
BETAS = (0.0, 15.0, 45.0, 90.0)
OMEGA = 2 * np.pi / 20000


def ehat(beta, t):
    b = np.radians(beta)
    return np.array([np.sin(b) * np.cos(OMEGA * t), np.sin(b) * np.sin(OMEGA * t), np.cos(b)])


# ------------------------------------------------------------------------------------------------ route 33 runners
def run_spin_m(dw, ds, beta, J, sigma, rng):
    n = len(dw); sb = d4.rotq(np.c_[np.zeros(n), np.zeros(n), ds + 0.2])
    q = d4.start_frames(n, "sync", rng); acc = np.zeros((n, n)); c = 0; ax = d4.Axis()
    for t in range(BURN + T):
        q = d4.unit(d4.qmul(d4.qmul(d4.rotq(dw + 0.2 * ehat(beta, t)), q), sb))
        q = d4.couple_frames(q, J, sigma, rng)
        if t >= BURN and (t - BURN) % 4 == 0:
            acc += (4 * (q @ q.T) ** 2 - 1) / 3; c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            ax.add(d4.body_z(q))
    return acc / c, ax.wander()


def run_ss_m(s, wv, beta, J, sigma, rng, f=0.75):
    m = len(s); c0s, c3s = 1 - f, f
    a = np.zeros(m); nv = np.tile([0.0, 0.0, 1.0], (m, 1)); acc = np.zeros((m, m)); c = 0; ax = d4.Axis()
    for t in range(BURN + T):
        a = a + 0.2 + s
        nv = d4.unit(d4.rodrigues(nv, wv + 0.2 * ehat(beta, t)))
        z = np.exp(1j * a)
        Cm = np.real(np.outer(z, np.conj(z))); Sm = np.imag(np.outer(np.conj(z), z)); A = c0s + c3s * (nv @ nv.T)
        a = a + (J / m) * np.sum(A * Sm, axis=1) + sigma * rng.standard_normal(m)
        g = (J / m) * c3s * (Cm @ nv); g -= (g * nv).sum(1)[:, None] * nv
        xi = sigma * rng.standard_normal((m, 3)); xi -= (xi * nv).sum(1)[:, None] * nv
        nv = d4.unit(nv + g + xi)
        if t >= BURN and (t - BURN) % 4 == 0:
            z = np.exp(1j * a)
            acc += np.real(np.outer(z, np.conj(z))) * (c0s + c3s * (nv @ nv.T)); c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            ax.add(nv)
    return acc / c, ax.wander()


def run_ps_m(wu, wv, beta, J, sigma, rng):
    m = len(wu)
    u = np.tile(np.array([1.0 + 0j, 0j]), (m, 1)); v = u.copy(); Uv = d4.su2(wv)
    acc = np.zeros((m, m)); c = 0; bs = [np.zeros(3), np.zeros(3)]; bc = 0
    for t in range(BURN + T):
        u = np.einsum("nij,nj->ni", d4.su2(wu + 0.2 * ehat(beta, t)), u); v = np.einsum("nij,nj->ni", Uv, v)
        Gu = np.conj(u) @ u.T; Gv = np.conj(v) @ v.T
        fu = (J / m) * np.einsum("ji,jk->ik", Gv, u)
        fv = (J / m) * np.einsum("ji,jk->ik", Gu, v)
        fu -= np.real(np.sum(np.conj(u) * fu, 1))[:, None] * u
        fv -= np.real(np.sum(np.conj(v) * fv, 1))[:, None] * v
        xu = sigma * (rng.standard_normal((m, 2)) + 1j * rng.standard_normal((m, 2))) / np.sqrt(2)
        xv = sigma * (rng.standard_normal((m, 2)) + 1j * rng.standard_normal((m, 2))) / np.sqrt(2)
        u = d4.cunit(u + fu + xu); v = d4.cunit(v + fv + xv)
        if t >= BURN and (t - BURN) % 4 == 0:
            Gu = np.conj(u) @ u.T; Gv = np.conj(v) @ v.T
            acc += np.real(Gu * Gv.T); c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            Ul, _, Vh = np.linalg.svd((u.T @ np.conj(v)) / m)
            bs[0] += d4.bloch(Ul[:, 0]); bs[1] += d4.bloch(np.conj(Vh[0, :])); bc += 1
    return acc / c, 1 - min(np.linalg.norm(bs[0]), np.linalg.norm(bs[1])) / bc


def route33(part):
    N = 120; J = 0.1; sig = 0.02
    base = np.random.default_rng(4600 + ord(part)); seed = 4700 + ord(part)
    if part == "s":
        name, dd = "frame with an independent spin", 3
        X = np.c_[d4.demean(d4.ball(N, 3, 0.05, base)), d4.demean(base.uniform(-0.05, 0.05, N))]
        run = lambda b, r: run_spin_m(r[:, :3], r[:, 3], b, J, sig, np.random.default_rng(seed))
    elif part == "u":
        name, dd = "untwisted clock, f = 0.75", 3
        X = np.c_[d4.demean(base.uniform(-0.02, 0.02, N)), d4.demean(d4.ball(N, 3, 0.02, base))]
        run = lambda b, r: run_ss_m(r[:, 0], r[:, 1:], b, J, sig, np.random.default_rng(seed))
    else:
        name, dd = "no selector", 5
        X = np.c_[d4.demean(d4.ball(N, 3, 0.05, base)), d4.demean(d4.ball(N, 3, 0.05, base))]
        run = lambda b, r: run_ps_m(r[:, :3], r[:, 3:], b, J, sig, np.random.default_rng(seed))
    Z = np.zeros_like(X)
    print(f"ROUTE 33 clock {part}: {name}; d = {dd}; the turning axis moves: e(t) = (sin b cos Wt, sin b sin Wt, cos b), W = 2 pi / 20000\n")
    rows = []
    for beta in BETAS:
        Of, _ = run(beta, Z); floor = d4.embed(Of)[0][0]; pre = d4.one_cloud(Of)
        O, wander = run(beta, X)
        k, frac = d4.measure_k(O, floor, X)
        eh, rho, rel = d4.rho_of(O, floor, X, dd)
        kk = k if (pre and frac >= 0.8) else None
        rows.append((beta, kk, rho, rel, wander))
        print(f"   beta = {beta:4.0f}: measured wander {wander:.3f}; floor {floor:.4f} (one cloud {'yes' if pre else 'NO'}); "
              f"mean overlap {np.mean(O):.3f}; explained {frac:.3f}; k = {kk}")
        print("      rate-driven eigenvalues " + ", ".join(f"{x:.3g}" for x in eh) + f"; e_(d+1) = {rel:.2f} x floor; rho = {rho:.4f}")
    wd = [r[4] for r in rows]
    manip = wd[0] <= 0.05 and wd[3] >= 0.5 and all(wd[i + 1] >= wd[i] for i in range(3))
    if not manip:
        print(f"\nRESULT clock {part}: manipulation check FAILS (wander {', '.join(f'{x:.3f}' for x in wd)}) -> UNRESOLVED (the setting did not hold)")
        return
    lo = min(rows, key=lambda r: r[4]); hi = max(rows, key=lambda r: r[4]); g = hi[2] / lo[2]
    v = "CONFIRMED" if (g >= 5 and hi[1] == dd + 1) else "REFUTED" if g < 2 else "PARTIAL"
    print(f"\nRESULT clock {part}: manipulation check passes (wander {', '.join(f'{x:.3f}' for x in wd)}); "
          f"rho(largest wander)/rho(smallest) = {g:.1f}; k at largest wander = {hi[1]} (d + 1 = {dd + 1}) -> {v}")


# ------------------------------------------------------------------------------------------------ route 34
def run_top_m(dL, Lc, J, sigma, rng, start, m, burn, T, perturb=0.0, tilt_every=0):
    n = len(dL); L = dL + Lc
    q = d4.start_frames(n, start, rng)
    if perturb:
        p = perturb * rng.standard_normal((n, 4)); p -= (p * q).sum(1)[:, None] * q; q = d4.unit(q + p)
    acc = np.zeros((n, n)); c = 0; ax = d4.Axis(); tilt = 0.0; Lh = d4.unit(Lc[None, :])[0] if np.linalg.norm(Lc) > 0 else None
    for t in range(burn + T):
        for _ in range(m):
            nz = d4.body_z(q)
            q = d4.unit(d4.qmul(d4.rotq((L - 0.5 * (L * nz).sum(1)[:, None] * nz) / m), q))
        q = d4.couple_frames(q, J, sigma, rng)
        if tilt_every and t % tilt_every == 0 and Lh is not None:
            tilt = max(tilt, float(np.arccos(np.clip(d4.unit(d4.body_z(q).sum(0)) @ Lh, -1, 1))))
        if t >= burn and (t - burn) % 4 == 0:
            acc += (4 * (q @ q.T) ** 2 - 1) / 3; c += 1
        if t >= burn and (t - burn) % 100 == 0:
            ax.add(d4.body_z(q))
    return acc / max(c, 1), ax.wander(), tilt


def route34():
    N = 120; J = 0.1; z3 = np.zeros((N, 3)); zhat = np.array([0.0, 0.0, 1.0])
    print("ROUTE 34: the native rigid body (flat disk, I = 1:1:2) at a finer step; m sub-steps of the free-top turning per tick\n")
    print("G1  stability without jitter: synchronised start + 1e-3 tilt per frame, L = |L| z, 5,000 ticks")
    g1 = {}
    for (m, Lm) in ((1, 0.2), (4, 0.2), (16, 0.2), (1, 0.05)):
        _, _, tilt = run_top_m(z3, Lm * zhat, J, 0.0, np.random.default_rng(4800), "sync", m, 0, 5000, perturb=1e-3, tilt_every=50)
        g1[(m, Lm)] = "GROWS" if tilt > 0.05 else "STAYS" if tilt < 0.005 else "IN BETWEEN"
        print(f"   m = {m:2d}, |L| = {Lm}: largest tilt of the mean axis from L {tilt:.5f} rad -> {g1[(m, Lm)]}")
    print("\nG2  wander under jitter (sigma = 0.02): synchronised start, L = |L| z, 20,000 ticks")
    g2 = {}
    for (m, Lm) in ((1, 0.2), (4, 0.2), (16, 0.2), (1, 0.05), (1, 0.02)):
        _, wnd, _ = run_top_m(z3, Lm * zhat, J, 0.02, np.random.default_rng(4810), "sync", m, 0, 20000)
        g2[(m, Lm)] = wnd
        print(f"   m = {m:2d}, |L| = {Lm}: axis wander {wnd:.4f}")
    disc = g1[(1, 0.2)] == "GROWS" and g1[(16, 0.2)] == "STAYS" and g2[(16, 0.2)] <= 0.5 * g2[(1, 0.2)]
    real = g1[(16, 0.2)] == "GROWS" or g2[(16, 0.2)] >= 0.5
    print(f"\n   -> {'A DISCRETENESS EFFECT' if disc else 'AN INSTABILITY OF THE MOTION ITSELF' if real else 'UNCLEAR'}")
    print("\nG3  the count at m = 16: route 32a's configuration (N = 120, R = 0.05, sigma = 0.02, seed 4501)")
    dL = d4.ball(N, 3, 0.05, np.random.default_rng(4501 + 50)); ok = True
    for arm, (d_, Lc) in (("still", (d4.demean(dL), np.zeros(3))), ("moving", (dL, np.array([0.0, 0.0, 0.2])))):
        Of, _, _ = run_top_m(z3, Lc, J, 0.02, np.random.default_rng(4501), "random", 16, BURN, T)
        floor = d4.embed(Of)[0][0]; pre = d4.one_cloud(Of)
        O, wnd, _ = run_top_m(d_, Lc, J, 0.02, np.random.default_rng(4501), "random", 16, BURN, T)
        k, frac = d4.measure_k(O, floor, d_); eh, rho, rel = d4.rho_of(O, floor, d_, 3)
        good = pre and frac >= 0.8 and k == 3 and rel <= 2; ok &= good
        print(f"   {arm}: floor {floor:.4f} (one cloud {'yes' if pre else 'NO'}); explained {frac:.3f}; wander {wnd:.3f}; k = {k}; "
              f"rate-driven eigenvalues " + ", ".join(f"{x:.3g}" for x in eh) + f"; e_4 = {rel:.2f} x floor -> {'3, clean' if good else 'NOT a clean 3'}")
    print(f"   -> {'THE THREE HOLDS AT THE FINEST STEP' if ok else 'the three does NOT hold cleanly at the finest step'}")


if __name__ == "__main__":
    arg = sys.argv[1]
    print(f"D3 route {arg}.  Prereg: preregs/D3_routes33_34_prereg.md\n")
    route33(arg[2]) if arg.startswith("33") else route34()
