#!/usr/bin/env python3
"""D3, routes 7 and 9 -- identical clocks with grown relations; polarity (anti-step) and whether it persists.

Pre-registration: ../preregs/D3_routes789_prereg.md (registered 2026-11-23, before this script).
Dynamics (route 6): theta_i += omega_i + (K/N) sum_j w_ij sin(theta_j - theta_i) + sigma xi;
                    w_ij += eps [cos(theta_i - theta_j) - w_ij]   (eps = 0: fixed links).
Polarity-aware distance: d_ij = sqrt(2 - 2 Re<e^{i(theta_i - theta_j)}>)  (Euclidean; 0 in step, 2 anti-step).
Standalone. Runtime: a few minutes.

RUN NOTE (2026-11-23, after the run of record; code unchanged): route 7 -- identical clocks split into TWO groups
  locked in ANTI-STEP at every setting (111/9, 66/54, 63/57, 65/55); links +0.987 within, -0.987 between; every in-step
  and anti-step relation holds in all 20 batches (1.000). Polarity is persistent and relational (no labels exist).
  Geometry: two points (MDS 1) -> FAIL for three. Route 9: no polarity without grown links (9b: 0 of 3911 locked
  pairs); 9a: no locking at this coupling.
"""
import math

import numpy as np

N, SIGMA = 120, 0.05
BURN, T, EVERY, NB = 20000, 400000, 4, 20


def run(omega, K, eps, w0, rng):
    n = len(omega)
    th = rng.uniform(0, 2 * np.pi, n)
    w = np.full((n, n), float(w0))
    accC = np.zeros((NB, n, n), complex)
    accW = np.zeros((NB, n, n))
    per = T // NB
    for t in range(BURN + T):
        z = np.exp(1j * th)
        th = th + omega + (K / n) * np.imag(np.conj(z) * (w @ z)) + SIGMA * rng.standard_normal(n)
        zz = np.exp(1j * th)
        if eps > 0:
            w += eps * (np.real(np.outer(zz, np.conj(zz))) - w)
        if t >= BURN and (t - BURN) % EVERY == 0:
            b = min((t - BURN) // per, NB - 1)
            accC[b] += np.outer(zz, np.conj(zz))
            accW[b] += w
    accC /= (per / EVERY); accW /= (per / EVERY)
    return accC, accW


def components(adj):
    n = adj.shape[0]
    lab = -np.ones(n, int); c = 0
    for s in range(n):
        if lab[s] >= 0:
            continue
        stack = [s]; lab[s] = c
        while stack:
            u = stack.pop()
            for v in np.nonzero(adj[u])[0]:
                if lab[v] < 0:
                    lab[v] = c; stack.append(v)
        c += 1
    return lab


def analyse(accC, accW, label):
    c = accC.mean(axis=0)
    Wm = accW.mean(axis=0)
    n = c.shape[0]
    off = ~np.eye(n, dtype=bool)
    mag, ang = np.abs(c), np.angle(c)
    instep = (mag > 0.5) & (np.abs(ang) < np.pi / 4) & off
    anti = (mag > 0.5) & (np.abs(ang) > 5 * np.pi / 6) & off
    lab = components(instep)
    sizes = np.bincount(lab)
    groups = [np.nonzero(lab == g)[0] for g in range(len(sizes)) if sizes[g] >= 3]
    # polarity between groups
    gpairs, anti_g, links = 0, 0, []
    for a in range(len(groups)):
        for b in range(a + 1, len(groups)):
            gpairs += 1
            mc = c[np.ix_(groups[a], groups[b])].mean()
            if abs(mc) > 0.5 and abs(abs(np.angle(mc)) - np.pi) < np.pi / 6:
                anti_g += 1
                links.append(Wm[np.ix_(groups[a], groups[b])].mean())
    # persistence across batches
    def holds(cb, kind):
        m, a = np.abs(cb), np.angle(cb)
        return ((m > 0.5) & (np.abs(a) < np.pi / 4)) if kind == "in" else ((m > 0.5) & (np.abs(a) > 5 * np.pi / 6))
    per_in = np.all([holds(cb, "in") for cb in accC], axis=0)
    per_an = np.all([holds(cb, "an") for cb in accC], axis=0)
    f_in = per_in[instep].mean() if instep.any() else float("nan")
    f_an = per_an[anti].mean() if anti.any() else float("nan")
    locked = (mag > 0.5) & off
    frac_anti = anti.sum() / locked.sum() if locked.any() else 0.0
    # polarity-aware geometry
    d = np.sqrt(np.clip(2 - 2 * np.real(c), 0, None)); np.fill_diagonal(d, 0.0)
    Jc = np.eye(n) - np.ones((n, n)) / n
    ev = np.sort(np.linalg.eigvalsh(-0.5 * Jc @ (d ** 2) @ Jc))[::-1]
    nsig = int(np.sum(ev > 0.05 * ev[0]))
    rs = np.sort(d[off]); lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
    if hi - lo > 1e-6 and lo > 0:
        grid = np.linspace(lo, hi, 25)
        slope = np.polyfit(np.log(grid), np.log(np.maximum([np.sum(rs < r) for r in grid], 1)), 1)[0]
    else:
        slope = float("nan")
    print(f"  {label}")
    print(f"    G1 points: {len(groups)} groups locked in step, sizes {sorted((len(g) for g in groups), reverse=True)[:8]}; "
          f"clocks in no group: {n - sum(len(g) for g in groups)}")
    print(f"    G2 polarity: group pairs in ANTI-STEP {anti_g} of {gpairs}" +
          (f"; mean link between them {np.mean(links):+.3f}" if links else "") +
          f";  pair level: {anti.sum() // 2} anti-step of {locked.sum() // 2} locked pairs ({100 * frac_anti:.1f}%)")
    print(f"    G3 persistence (holds in all 20 batches): in-step relations {f_in:.3f}; anti-step relations "
          f"{'n/a' if math.isnan(f_an) else f'{f_an:.3f}'}")
    print(f"    links: range {Wm[off].min():+.3f} .. {Wm[off].max():+.3f}, fraction negative {np.mean(Wm[off] < 0):.3f}")
    print(f"    G4 polarity-aware distance: MDS above 5% {nsig} (top five " + ", ".join(f"{e:.3g}" for e in ev[:5]) +
          f"); distances {rs.min():.3f} .. {rs.max():.3f}; correlation dimension [{lo:.3f}, {hi:.3f}]: {slope:.2f}")
    return dict(groups=len(groups), anti=anti_g, frac_anti=frac_anti, f_an=f_an, three=(nsig == 3 and 2.7 <= slope <= 3.3))


def main():
    print("D3 routes 7 and 9 -- no labels; polarity.  Prereg: preregs/D3_routes789_prereg.md\n")
    print("=" * 100)
    print("ROUTE 7  identical clocks (one rate for all), grown relations, K = 0.1, sigma = 0.05")
    print("=" * 100)
    r7 = []
    for i, (eps, w0) in enumerate([(0.01, 1), (0.05, 1), (0.01, 0), (0.05, 0)]):
        rng = np.random.default_rng(700 + i)
        accC, accW = run(np.zeros(N), 0.1, eps, w0, rng)
        r7.append(analyse(accC, accW, f"eps_w = {eps}, links start at {w0}"))
    print()
    print("=" * 100)
    print("ROUTE 9  polarity in populations with different rates")
    print("=" * 100)
    rng = np.random.default_rng(901)
    accC, accW = run(rng.uniform(-0.05, 0.05, N), 0.1, 0.01, 1, rng)
    r9a = analyse(accC, accW, "9a  route 6's population (rates +-0.05, eps_w = 0.01, links start at 1)")
    rng = np.random.default_rng(902)
    accC, accW = run(rng.uniform(-0.05, 0.05, N), 0.06, 0.0, 1, rng)
    r9b = analyse(accC, accW, "9b  route 1's population, fixed links (K = 0.06)  [check]")
    print()
    print("=" * 100)
    print(f"VERDICT route 7: {'PASS' if all(r['three'] for r in r7) else 'FAIL'}   groups per setting {[r['groups'] for r in r7]}, "
          f"anti-step group pairs {[r['anti'] for r in r7]}")
    print(f"VERDICT route 9: {'PASS' if r9a['three'] else 'FAIL'} (dimension);  polarity: 9a anti-step {100 * r9a['frac_anti']:.1f}% of locked "
          f"pairs, 9b {100 * r9b['frac_anti']:.1f}%")


if __name__ == "__main__":
    main()
