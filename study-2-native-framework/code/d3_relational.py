#!/usr/bin/env python3
"""D3, route 6 -- a relational third property: relations grown from history (adaptive links).

Pre-registration: ../preregs/D3_routes456_prereg.md (route 6; registered 2026-11-23, before this script).
Each pair carries a link w_ij (all start at 1: no prior relations). Each tick:
  theta_i += omega_i + (K/N) sum_j w_ij sin(theta_j - theta_i) + sigma xi
  w_ij    += eps_w [cos(theta_i - theta_j) - w_ij]          (the link is a record of past syncing)
Distance d = -ln |<e^{i(theta_i - theta_j)}>|. Standalone. Runtime: a few minutes.

RUN NOTE (2026-11-23, after the run of record; code unchanged): VERDICT FAIL. Grown links split the population
  into 13-14 points (route 5's fixed links gave one) -- the first route to give many points from no prior
  relations. WHY it fails: the points are bands of similar rate; identical clocks always share a point
  (d3_relational_twin_check.py: 0 of 20 twin pairs split, two fresh seeds; the run of record's 4 twin
  outliers were noise). The geometry is not three-dimensional (MDS 39-46; correlation dimension 4.06-4.25).

CORRECTION (2026-11-23, later the same day): the "13-14 points" and "twins never split" are ARTEFACTS of the
  cluster criterion (mean rates within 1e-3). 120 rates over 0.1 are ~8e-4 apart, so neighbours chain with no
  locking at all: the SAME rates with NO coupling give 17 / 18 / 21 such "points". Twins have identical rates and
  so always share a group. Route 9a (d3_polarity.py) finds no locked pairs (|c| > 0.5) in this population. What
  stands: the geometry is not three-dimensional. Withdrawn: "the first many-point route".
"""
import itertools
import math

import numpy as np

SEED = 20261127
W, N, NTWIN, K, SIGMA = 0.1, 120, 20, 0.1, 0.05
EPS = [0.001, 0.01, 0.05]
BURN, T, EVERY, NB = 20000, 400000, 4, 20


def run(omega, eps, rng):
    n = len(omega)
    th = rng.uniform(0, 2 * np.pi, n)
    w = np.ones((n, n))
    accC = np.zeros((NB, n, n), complex)
    accW = np.zeros((NB, n, n))
    per = T // NB
    th0 = None
    for t in range(BURN + T):
        z = np.exp(1j * th)
        th = th + omega + (K / n) * np.imag(np.conj(z) * (w @ z)) + SIGMA * rng.standard_normal(n)
        zz = np.exp(1j * th)
        w += eps * (np.real(np.outer(zz, np.conj(zz))) - w)
        if t == BURN:
            th0 = th.copy()
        if t >= BURN and (t - BURN) % EVERY == 0:
            b = min((t - BURN) // per, NB - 1)
            accC[b] += np.outer(zz, np.conj(zz))
            accW[b] += w
    accC /= (per / EVERY); accW /= (per / EVERY)
    Cm = np.abs(accC.mean(axis=0)); Cs = np.abs(accC).std(axis=0, ddof=1) / math.sqrt(NB)
    Wm = accW.mean(axis=0); Ws = accW.std(axis=0, ddof=1) / math.sqrt(NB)
    Om = (th - th0) / (T - 1)
    return Cm, Cs, Wm, Ws, Om


def clusters(Om, tol=1e-3):
    order = np.argsort(Om)
    groups, cur = [], [order[0]]
    for a, b in zip(order[:-1], order[1:]):
        if Om[b] - Om[a] < tol:
            cur.append(b)
        else:
            groups.append(cur); cur = [b]
    groups.append(cur)
    return [g for g in groups if len(g) >= 3]


def geometry(Cm, Cs):
    n = Cm.shape[0]
    np.fill_diagonal(Cm, 1.0)
    d = -np.log(np.clip(Cm, 1e-300, None)); sd = Cs / np.clip(Cm, 1e-300, None); np.fill_diagonal(sd, 0.0)
    off = d[~np.eye(n, dtype=bool)]
    nviol, worst = 0, -1e9
    for i, j, k in itertools.combinations(range(n), 3):
        for a, b, c in ((i, j, k), (j, k, i), (k, i, j)):
            s = math.sqrt(sd[a, c] ** 2 + sd[a, b] ** 2 + sd[b, c] ** 2)
            zv = (d[a, c] - d[a, b] - d[b, c]) / s if s > 0 else 0.0
            worst = max(worst, zv); nviol += zv > 5
    Jc = np.eye(n) - np.ones((n, n)) / n
    ev = np.sort(np.linalg.eigvalsh(-0.5 * Jc @ (d ** 2) @ Jc))[::-1]
    nsig = int(np.sum(ev > 0.05 * ev[0]))
    rs = np.sort(off); lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
    grid = np.linspace(lo, hi, 25)
    slope = np.polyfit(np.log(grid), np.log([np.sum(rs < r) for r in grid]), 1)[0]
    return dict(off=off, nviol=nviol, worst=worst, nsig=nsig, ev=ev, slope=slope, lo=lo, hi=hi)


def main():
    rng = np.random.default_rng(SEED)
    print("D3 route 6 -- relations grown from history.  Prereg: preregs/D3_routes456_prereg.md\n")
    base = rng.uniform(-W / 2, W / 2, N - NTWIN)
    omega = np.concatenate([base, base[:NTWIN]])
    twins = [(a, N - NTWIN + a) for a in range(NTWIN)]
    out = []
    for eps in EPS:
        print("=" * 100)
        print(f"Setting eps_w = {eps}  (K = {K}, sigma = {SIGMA}, N = {N}, {NTWIN} twin pairs; links start equal at 1)")
        print("=" * 100)
        Cm, Cs, Wm, Ws, Om = run(omega, eps, rng)
        offw = Wm[~np.eye(N, dtype=bool)]
        spread = offw.std()
        tw, tc = 0.0, 0
        for a, b in twins:
            for k in range(N):
                if k in (a, b):
                    continue
                s = math.hypot(Ws[a, k], Ws[b, k])
                zv = abs(Wm[a, k] - Wm[b, k]) / s if s > 0 else 0.0
                tw = max(tw, zv); tc += zv > 5
        diff_rel = spread > 0.1 and tc > 0
        big = clusters(Om)
        print(f"  G1 relations: spread of links over pairs {spread:.3f} (> 0.1: {spread > 0.1}); links range {offw.min():.3f} .. {offw.max():.3f}")
        print(f"     twins' link rows differ beyond 5 sigma in {tc} comparisons (worst {tw:.1f}) -> "
              f"{'relations go BEYOND the labels' if tc > 0 else 'relations follow the labels'}")
        print(f"  G2 points: {len(big)} clusters, sizes {sorted((len(g) for g in big), reverse=True)[:8]}; "
              f"drifting {N - sum(len(g) for g in big)}")
        G = geometry(Cm.copy(), Cs)
        print(f"  G3 triangle beyond 5 sigma: {G['nviol']} (worst {G['worst']:+.1f})")
        print(f"  G4 MDS above 5%: {G['nsig']} (top five " + ", ".join(f"{e:.3g}" for e in G['ev'][:5]) +
              f");  correlation dimension on [{G['lo']:.2f}, {G['hi']:.2f}]: {G['slope']:.2f}\n")
        out.append(dict(rel=diff_rel, three=(G['nsig'] == 3 and 2.7 <= G['slope'] <= 3.3)))
    print("=" * 100)
    rel = any(o["rel"] for o in out); three = all(o["three"] for o in out)
    print(f"VERDICT: {'PASS' if (rel and three) else 'FAIL'}   relations differentiated (some setting): {rel}   three at all settings: {three}")


if __name__ == "__main__":
    main()
