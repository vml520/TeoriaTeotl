#!/usr/bin/env python3
"""D3, route 11 -- the surviving amplitude window, 1 < lam/K < 1.67.

Pre-registration: ../preregs/D3_routes10_11_prereg.md (route 11; registered 2026-11-23, before this script).
Route 4's model: turn; settle -lam(|psi|^2 - 1) psi + (K/N) sum (psi_j - psi_i); jitter sigma (re, im).
G0 alive: mean amplitude within 20% of sqrt(1 - K/lam). G1 resonance p:q != 1:1. G2 polarity-aware dimension.
Standalone. Runtime: a few minutes.

RUN NOTE (2026-11-23, after the run of record; code unchanged): VERDICT FAIL. The clocks are alive exactly as predicted
  (0.419 / 0.536 / 0.571 vs sqrt(1 - K/lam) = 0.408 / 0.535 / 0.577 -- the death line confirmed), and still NO pair locks
  at p:q != 1:1. Resonance is now closed for the native coupling in every form tested (phase, stiff, dead, live amplitude).
"""
import itertools
import math

import numpy as np

N, SIGMA = 120, 0.05
SETTINGS = [(0.36, 0.3), (0.42, 0.3), (0.15, 0.1)]
BURN, T, EVERY, NB = 20000, 400000, 4, 20
PQ = [(1, 1), (1, 2), (1, 3), (2, 3), (1, 4), (3, 4)]


def run(omega, lam, K, rng):
    n = len(omega)
    psi = np.exp(1j * rng.uniform(0, 2 * np.pi, n))
    acc = np.zeros((len(PQ), NB, n, n), complex)
    per = T // NB
    rs = []
    for t in range(BURN + T):
        psi = psi * np.exp(1j * omega)
        psi = psi - lam * (np.abs(psi) ** 2 - 1) * psi + K * (psi.mean() - psi) \
            + SIGMA * (rng.standard_normal(n) + 1j * rng.standard_normal(n))
        if t >= BURN and (t - BURN) % EVERY == 0:
            b = min((t - BURN) // per, NB - 1)
            u = psi / np.abs(psi)
            for idx, (p, q) in enumerate(PQ):
                acc[idx, b] += np.outer(u ** q, np.conj(u) ** p)
            rs.append(np.abs(psi).mean())
    acc /= (per / EVERY)
    return acc.mean(axis=1), np.abs(acc).std(axis=1, ddof=1) / math.sqrt(NB), float(np.mean(rs))


def main():
    rng = np.random.default_rng(20261129)
    print("D3 route 11 -- the surviving amplitude window.  Prereg: preregs/D3_routes10_11_prereg.md\n")
    omega = rng.uniform(0.2, 1.2, N)
    allpq = PQ + [(q, p) for p, q in PQ if p != q]
    out = []
    for lam, K in SETTINGS:
        pred = math.sqrt(1 - K / lam)
        print("=" * 100)
        print(f"lam = {lam}, K = {K} (lam/K = {lam / K:.2f}); predicted amplitude sqrt(1 - K/lam) = {pred:.3f}")
        print("=" * 100)
        Cm, Hs, rmean = run(omega, lam, K, rng)
        alive = abs(rmean - pred) / pred <= 0.2
        print(f"  G0 alive: mean amplitude {rmean:.3f} vs predicted {pred:.3f} -> {'ALIVE' if alive else 'not as predicted'}")
        Hm = np.abs(Cm)
        Hall = np.concatenate([Hm, np.transpose(Hm[1:], (0, 2, 1))]); Sall = np.concatenate([Hs, np.transpose(Hs[1:], (0, 2, 1))])
        best = np.argmax(Hall, axis=0)
        Hb = np.take_along_axis(Hall, best[None], 0)[0]; Sb = np.take_along_axis(Sall, best[None], 0)[0]
        nres, n11, ratios = 0, 0, {}
        for i, j in itertools.combinations(range(N), 2):
            pq = allpq[best[i, j]]
            if Hb[i, j] > 10 * Sb[i, j]:
                if pq == (1, 1):
                    n11 += 1
                else:
                    nres += 1; ratios[pq] = ratios.get(pq, 0) + 1
        print(f"  G1 resonance: p:q != 1:1 above 10 sigma: {nres} (1:1: {n11}) of {N * (N - 1) // 2}" +
              (("; " + ", ".join(f"{p}:{q} x{c}" for (p, q), c in sorted(ratios.items(), key=lambda x: -x[1]))) if ratios else ""))
        c = Cm[0]
        d = np.sqrt(np.clip(2 - 2 * np.real(c), 0, None)); np.fill_diagonal(d, 0.0)
        Jc = np.eye(N) - np.ones((N, N)) / N
        ev = np.sort(np.linalg.eigvalsh(-0.5 * Jc @ (d ** 2) @ Jc))[::-1]
        nsig = int(np.sum(ev > 0.05 * ev[0]))
        rs = np.sort(d[~np.eye(N, dtype=bool)]); lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
        grid = np.linspace(lo, hi, 25)
        slope = np.polyfit(np.log(grid), np.log(np.maximum([np.sum(rs < r) for r in grid], 1)), 1)[0]
        print(f"  G2 polarity-aware distance: MDS above 5% {nsig} (top five " + ", ".join(f"{e:.3g}" for e in ev[:5]) +
              f"); correlation dimension [{lo:.3f}, {hi:.3f}]: {slope:.2f}\n")
        out.append(dict(alive=alive, nres=nres, three=(nsig == 3 and 2.7 <= slope <= 3.3)))
    print("=" * 100)
    passed = all(o["three"] for o in out) and any(o["nres"] > 0 for o in out)
    print(f"VERDICT route 11: {'PASS' if passed else 'FAIL'}   alive {[o['alive'] for o in out]}   resonance pairs {[o['nres'] for o in out]}")


if __name__ == "__main__":
    main()
