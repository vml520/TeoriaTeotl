#!/usr/bin/env python3
"""D3, route 1 -- space from the syncing of clocks that have no prior relations.

Pre-registration: ../preregs/D3_prereg.md (with Amendment 1, both before this script ran).
N clocks, phases theta_i, rates omega_i (their only intrinsic property); no positions, no graph.
Each tick:  theta_i += omega_i  +  (K/N) sum_j sin(theta_j - theta_i)  +  sigma * xi
            (turning: moving reading)   (settling: weight reading's coupling)  (jitter, D1's P1)
Distance:   d_ij = -ln |< exp(i (theta_i - theta_j)) >|   (time average)

  G1 two-clock control (stationary density of the phase-difference chain)  [check]
  G2 metric axioms (triangle inequality; no violation beyond 5 sigma)       [check]
  G3 the lemma: twin clocks have identical rows (no difference beyond 5 sigma) [identity]
  G4 dimension: MDS eigenvalue count and correlation dimension; PASS needs 3 [DECIDES]
Runtime: about two minutes.

RUN NOTE (2026-11-23, added after the run of record; the code below is unchanged and ran as recorded):
  VERDICT FAIL (G1 PASS, G2 PASS, G3 FAIL, G4 FAIL). The verdict rests on G4: no setting gives three
  dimensions (MDS 9 / 7 / 35 eigenvalues; correlation dimension 2.98 / 1.71 / 3.77, moving with K and sigma).
  G3's single 5.2-sigma twin comparison (of 2360, at K = 0.03, sigma = 0.10) sat near the noise floor of
  |<e^{i phi}>|; d3_g3_floor_check.py reruns that setting with fresh seeds at twice the length and finds the
  worst twin difference at 3.7 and 4.1 sigma. The lemma holds; the outlier was a fluctuation.
"""
import itertools
import math

import numpy as np

SEED = 20261123
W, N, NTWIN = 0.1, 120, 20
SETTINGS = [(0.03, 0.05), (0.06, 0.05), (0.03, 0.10)]
BURN, T, EVERY, NB = 20000, 400000, 4, 20


def run_population(omega, K, sigma, rng, T=T):
    n = len(omega)
    th = rng.uniform(0, 2 * np.pi, n)
    acc = np.zeros((NB, n, n), complex)
    per = T // NB
    for t in range(BURN + T):
        z = np.exp(1j * th)
        m = z.mean()
        th = th + omega + K * np.imag(m * np.conj(z)) + sigma * rng.standard_normal(n)
        if t >= BURN and (t - BURN) % EVERY == 0:
            b = min((t - BURN) // per, NB - 1)
            acc[b] += np.outer(z, np.conj(z))
    acc /= (per / EVERY)
    Cb = np.abs(acc)                              # per-batch |<e^{i(th_i - th_j)}>|
    Cm = np.abs(acc.mean(axis=0))
    Cs = Cb.std(axis=0, ddof=1) / math.sqrt(NB)
    return Cm, Cs


def two_clock_kernel(dw, K, sigma, M=2000):
    phi = np.linspace(-np.pi, np.pi, M, endpoint=False)
    h = phi[1] - phi[0]
    mu = phi + dw - K * np.sin(phi)
    s2 = 2 * sigma ** 2
    P = np.zeros((M, M))
    for wrap in range(-3, 4):
        diff = phi[None, :] - mu[:, None] + 2 * np.pi * wrap
        P += np.exp(-diff ** 2 / (2 * s2))
    P /= P.sum(axis=1, keepdims=True)
    p = np.ones(M) / M
    for _ in range(20000):
        p2 = p @ P
        if np.max(np.abs(p2 - p)) < 1e-15:
            break
        p = p2
    return abs(np.sum(p * np.exp(1j * phi)))


def main():
    rng = np.random.default_rng(SEED)
    verdict = {}
    print("D3 route 1 -- syncing among clocks with no prior relations.  Prereg: preregs/D3_prereg.md (+ Amendment 1)\n")

    # ------------------------------------------------------------------ G1
    print("=" * 96)
    print("G1  control: two clocks, simulated |<e^{i phi}>| vs the stationary density of the phase-difference chain")
    print("=" * 96)
    g1 = True
    K, sigma = SETTINGS[0]
    for dw in (0.0, 0.02, 0.05):
        ref = two_clock_kernel(dw, K, sigma)
        Cm, Cs = run_population(np.array([dw / 2, -dw / 2]), K, sigma, rng, T=1_000_000)
        c, e = Cm[0, 1], Cs[0, 1]
        pull = (c - ref) / e
        g1 &= abs(pull) <= 3
        print(f"  dw = {dw:.2f}: simulated {c:.5f} +- {e:.5f}   kernel {ref:.5f}   pull {pull:+.2f}")
    verdict["G1"] = g1
    print(f"  G1: {'PASS' if g1 else 'FAIL'}\n")

    # ------------------------------------------------------------------ populations
    base = rng.uniform(-W / 2, W / 2, N - NTWIN)
    omega = np.concatenate([base, base[:NTWIN]])           # clocks N-NTWIN.. are twins of 0..NTWIN-1
    g2 = g3 = True
    g4 = True
    for K, sigma in SETTINGS:
        print("=" * 96)
        print(f"Setting K = {K}, sigma = {sigma}  (N = {N}, rates uniform over +-{W / 2}, {NTWIN} twin pairs)")
        print("=" * 96)
        Cm, Cs = run_population(omega, K, sigma, rng)
        np.fill_diagonal(Cm, 1.0)
        d = -np.log(np.clip(Cm, 1e-300, None))
        sd = Cs / np.clip(Cm, 1e-300, None)
        np.fill_diagonal(sd, 0.0)
        off = d[~np.eye(N, dtype=bool)]
        z = np.abs(np.exp(1j * 0))
        print(f"  distances: min {off.min():.3f}, median {np.median(off):.3f}, max {off.max():.3f};  "
              f"median sigma(d) {np.median(sd[~np.eye(N, dtype=bool)]):.3f}")
        # G2: triangle inequality
        worst, nviol, ntest = 0.0, 0, 0
        for i, j, k in itertools.combinations(range(N), 3):
            for a, b, c in ((i, j, k), (j, k, i), (k, i, j)):
                # d_ac <= d_ab + d_bc
                excess = d[a, c] - d[a, b] - d[b, c]
                s = math.sqrt(sd[a, c] ** 2 + sd[a, b] ** 2 + sd[b, c] ** 2)
                zval = excess / s if s > 0 else 0.0
                worst = max(worst, zval)
                nviol += zval > 5
                ntest += 1
        ok2 = nviol == 0
        g2 &= ok2
        print(f"  G2 triangle inequality: {ntest} tests, violations beyond 5 sigma: {nviol} (worst {worst:+.1f} sigma)  "
              f"{'ok' if ok2 else 'FAIL'}")
        # G3: twins
        wz, nv = 0.0, 0
        for a in range(NTWIN):
            b = N - NTWIN + a
            for k in range(N):
                if k in (a, b):
                    continue
                s = math.sqrt(sd[a, k] ** 2 + sd[b, k] ** 2)
                zval = abs(d[a, k] - d[b, k]) / s if s > 0 else 0.0
                wz = max(wz, zval)
                nv += zval > 5
        ok3 = nv == 0
        g3 &= ok3
        print(f"  G3 twins: rows identical within noise -- beyond 5 sigma: {nv} (worst {wz:.1f} sigma)  {'ok' if ok3 else 'FAIL'}")
        # hub check: d_ij vs a_i + a_j
        A = np.vstack([np.eye(N)[i] + np.eye(N)[j] for i, j in itertools.combinations(range(N), 2)])
        y = np.array([d[i, j] for i, j in itertools.combinations(range(N), 2)])
        sol, *_ = np.linalg.lstsq(A, y, rcond=None)
        r2 = 1 - np.sum((A @ sol - y) ** 2) / np.sum((y - y.mean()) ** 2)
        print(f"  hub fit d_ij = a_i + a_j: R^2 = {r2:.4f}")
        # G4: dimension
        D2 = d ** 2
        J = np.eye(N) - np.ones((N, N)) / N
        Bm = -0.5 * J @ D2 @ J
        ev = np.sort(np.linalg.eigvalsh(Bm))[::-1]
        nsig = int(np.sum(ev > 0.05 * ev[0]))
        rs = np.sort(off)
        lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
        grid = np.linspace(lo, hi, 25)
        Nr = np.array([np.sum(rs < r) for r in grid])
        slope = np.polyfit(np.log(grid), np.log(Nr), 1)[0]
        ok4 = (nsig == 3) and (2.7 <= slope <= 3.3)
        g4 &= ok4
        print(f"  G4 MDS: eigenvalues above 5% of the largest: {nsig}  (top six: " + ", ".join(f"{e:.3g}" for e in ev[:6]) + ")")
        print(f"  G4 correlation dimension over the middle half of distances [{lo:.3f}, {hi:.3f}]: {slope:.2f}")
        print(f"  G4 at this setting: {'3 -- ok' if ok4 else 'not 3'}\n")
    verdict["G2"], verdict["G3"], verdict["G4"] = g2, g3, g4

    print("=" * 96)
    passed = all(verdict.values())
    print("VERDICT: " + ("PASS" if passed else "FAIL") + "   " + "  ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in verdict.items()))
    if not passed and verdict["G1"] and verdict["G3"]:
        print("  Syncing among clocks with no prior relations does not build three dimensions. The distance depends only")
        print("  on the clocks' rates (G3), and the geometry it gives is not three-dimensional (G4).")


if __name__ == "__main__":
    main()
