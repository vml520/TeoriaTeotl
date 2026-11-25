#!/usr/bin/env python3
"""D3, route 3 -- resonance (p:q) between clocks, with the framework's own coupling.

Pre-registration: ../preregs/D3_route3_prereg.md (registered 2026-11-23, before this script).
Each tick:  theta_i += omega_i + (K/N) sum_j sin(theta_j - theta_i) + sigma xi   (first harmonic only; no p:q put in)
Rates over 0.2 .. 1.2 rad per tick (the per-tick map is strongly nonlinear: circle-map Arnold tongues are native).
Resonance measure H_ij(p,q) = |< e^{i(q theta_i - p theta_j)} >|, coprime p,q <= 4.
Distance d_ij = -ln max_{p,q} H_ij(p,q).
Standalone. Runtime: a few minutes.

RUN NOTE (2026-11-23, added after the run of record; code unchanged): VERDICT FAIL. G2: with the first-harmonic
  coupling NO pair locked at p:q != 1:1 above 10 sigma, at any setting (0 of 7140). G4's twin outliers (6 at
  K = 0.1, worst 7.8 sigma) are an artefact of the max over 11 noisy (p,q) estimates at the noise floor:
  d3_twin_estimator_check.py finds all 8 fresh-seed outliers are twins that chose DIFFERENT (p,q), all at the
  floor; with the (1,1) coherence alone the worst is 3.4 sigma. d3_twin_check.py finds no persistent twin
  states (max 3.0 sigma, sign changing). The lemma holds.
"""
import itertools
import math

import numpy as np

SEED = 20261124
N, NTWIN = 120, 20
SETTINGS = [(0.1, 0.05), (0.3, 0.05), (0.3, 0.10)]
BURN, T, EVERY, NB = 20000, 400000, 4, 20
PQ = [(1, 1), (1, 2), (1, 3), (2, 3), (1, 4), (3, 4)]     # with transposes this covers all 11 coprime pairs <= 4


def run(omega, K, sigma, rng):
    n_ = len(omega)
    th = rng.uniform(0, 2 * np.pi, n_)
    acc = np.zeros((len(PQ), NB, n_, n_), complex)
    per = T // NB
    for t in range(BURN + T):
        z = np.exp(1j * th)
        m = z.mean()
        th = th + omega + K * np.imag(m * np.conj(z)) + sigma * rng.standard_normal(n_)
        if t >= BURN and (t - BURN) % EVERY == 0:
            b = min((t - BURN) // per, NB - 1)
            for idx, (p, q) in enumerate(PQ):
                acc[idx, b] += np.outer(np.exp(1j * q * th), np.exp(-1j * p * th))
    acc /= (per / EVERY)
    Hm = np.abs(acc.mean(axis=1))                                   # (pq, i, j): H_ij(p,q)
    Hs = np.abs(acc).std(axis=1, ddof=1) / math.sqrt(NB)
    return Hm, Hs


def two_clock_kernel(dw, K, sigma, M=2000):
    phi = np.linspace(-np.pi, np.pi, M, endpoint=False)
    mu = phi + dw - K * np.sin(phi)
    P = np.zeros((M, M))
    for wrap in range(-3, 4):
        diff = phi[None, :] - mu[:, None] + 2 * np.pi * wrap
        P += np.exp(-diff ** 2 / (4 * sigma ** 2))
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
    print("D3 route 3 -- resonance (p:q) with the framework's own coupling.  Prereg: preregs/D3_route3_prereg.md\n")

    # ---------------------------------------------------------------- G1
    print("=" * 100)
    print("G1  control: two clocks, (1,1) coherence vs the phase-difference chain's stationary density")
    print("=" * 100)
    K, sigma, dw = 0.1, 0.05, 0.05
    ref = two_clock_kernel(dw, K, sigma)
    Hm, Hs = run(np.array([0.7 + dw / 2, 0.7 - dw / 2]), K, sigma, rng)
    c, e = Hm[0, 0, 1], Hs[0, 0, 1]
    g1 = abs((c - ref) / e) <= 3
    print(f"  K = {K}, sigma = {sigma}, dw = {dw}: simulated {c:.5f} +- {e:.5f}   kernel {ref:.5f}   pull {(c - ref) / e:+.2f}   "
          f"{'PASS' if g1 else 'FAIL'}\n")

    base = rng.uniform(0.2, 1.2, N - NTWIN)
    omega = np.concatenate([base, base[:NTWIN]])
    twins = [(a, N - NTWIN + a) for a in range(NTWIN)]
    allpq = PQ + [(q, p) for p, q in PQ if p != q]
    results = []
    for K, sigma in SETTINGS:
        print("=" * 100)
        print(f"Setting K = {K}, sigma = {sigma}  (N = {N}, rates uniform over 0.2 .. 1.2 rad/tick, {NTWIN} twin pairs)")
        print("=" * 100)
        Hm, Hs = run(omega, K, sigma, rng)
        # H for all 11 ordered (p,q): (q,p) at (i,j) is the transpose of (p,q)
        Hall = np.concatenate([Hm, np.transpose(Hm[1:], (0, 2, 1))])
        Sall = np.concatenate([Hs, np.transpose(Hs[1:], (0, 2, 1))])
        best = np.argmax(Hall, axis=0)
        Hb = np.take_along_axis(Hall, best[None], 0)[0]
        Sb = np.take_along_axis(Sall, best[None], 0)[0]
        # G2: resonance present?
        nres, ratios, closeness = 0, {}, []
        for i, j in itertools.combinations(range(N), 2):
            pq = allpq[best[i, j]]
            if pq != (1, 1) and Hb[i, j] > 10 * Sb[i, j]:
                nres += 1
                ratios[pq] = ratios.get(pq, 0) + 1
                closeness.append(abs(omega[i] / omega[j] - pq[0] / pq[1]))
        n11 = sum(1 for i, j in itertools.combinations(range(N), 2) if allpq[best[i, j]] == (1, 1) and Hb[i, j] > 10 * Sb[i, j])
        print(f"  G2 resonance: pairs locked at p:q != 1:1 above 10 sigma: {nres}  (at 1:1: {n11}) of {N * (N - 1) // 2}")
        if ratios:
            print("     by ratio: " + ", ".join(f"{p}:{q} x{c}" for (p, q), c in sorted(ratios.items(), key=lambda x: -x[1]))
                  + f";  median |w_i/w_j - p/q| = {np.median(closeness):.4f}")
        np.fill_diagonal(Hb, 1.0)
        d = -np.log(np.clip(Hb, 1e-300, None))
        sd = Sb / np.clip(Hb, 1e-300, None)
        np.fill_diagonal(sd, 0.0)
        off = d[~np.eye(N, dtype=bool)]
        nviol, worst = 0, -1e9
        for i, j, k in itertools.combinations(range(N), 3):
            for a, b, c in ((i, j, k), (j, k, i), (k, i, j)):
                s = math.sqrt(sd[a, c] ** 2 + sd[a, b] ** 2 + sd[b, c] ** 2)
                zv = (d[a, c] - d[a, b] - d[b, c]) / s if s > 0 else 0.0
                worst = max(worst, zv)
                nviol += zv > 5
        tw, tn = 0.0, 0
        for a, b in twins:
            for k in range(N):
                if k in (a, b):
                    continue
                s = math.hypot(sd[a, k], sd[b, k])
                zv = abs(d[a, k] - d[b, k]) / s if s > 0 else 0.0
                tw = max(tw, zv)
                tn += zv > 5
        Jc = np.eye(N) - np.ones((N, N)) / N
        ev = np.sort(np.linalg.eigvalsh(-0.5 * Jc @ (d ** 2) @ Jc))[::-1]
        nsig = int(np.sum(ev > 0.05 * ev[0]))
        rs = np.sort(off)
        lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
        grid = np.linspace(lo, hi, 25)
        slope = np.polyfit(np.log(grid), np.log([np.sum(rs < r) for r in grid]), 1)[0]
        print(f"  distances: min {off.min():.3f}  median {np.median(off):.3f}  max {off.max():.3f}")
        print(f"  G3 triangle: violations beyond 5 sigma {nviol} (worst {worst:+.1f})   G4 twins: beyond 5 sigma {tn} (worst {tw:.1f})")
        print(f"  G5 MDS eigenvalues above 5%: {nsig} (top five " + ", ".join(f"{e:.3g}" for e in ev[:5])
              + f");  correlation dimension on [{lo:.2f}, {hi:.2f}]: {slope:.2f}\n")
        results.append(dict(nres=nres, nviol=nviol, tn=tn, nsig=nsig, slope=slope))

    print("=" * 100)
    present = any(r["nres"] > 0 for r in results)
    three = all(r["nsig"] == 3 and 2.7 <= r["slope"] <= 3.3 for r in results)
    v = "PASS (a metric dimension of three on the rate line)" if (three and present) else "FAIL"
    print(f"VERDICT: {v}")
    print(f"  G1 {g1}   G2 resonance present: {present}   G3 metric: {all(r['nviol'] == 0 for r in results)}   "
          f"G4 lemma: {all(r['tn'] == 0 for r in results)}   G5 three at all settings: {three}")


if __name__ == "__main__":
    main()
