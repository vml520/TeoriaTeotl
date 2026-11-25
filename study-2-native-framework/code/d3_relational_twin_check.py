#!/usr/bin/env python3
"""D3 route 6, diagnostic (added 2026-11-23, after the run of record d3_relational_out.txt).

At eps_w = 0.01 the run of record found twin clocks (equal rates) whose LINK ROWS differ beyond 5 sigma in
4 comparisons (worst 6.2). Question: do identical clocks end up in DIFFERENT points (clusters) through their
history -- a relation beyond the labels -- or is it noise? Fresh seeds; for each twin pair: mean rates, the
cluster each joins, and whether their link-row difference keeps its sign across all 20 batches.
Standalone; does not replace the run of record.

CORRECTION (2026-11-23): this check is VOID -- its cluster criterion (mean rates within 1e-3) groups clocks by
rate density, not locking (the same rates with no coupling give 18 and 21 such "points"), and twins share a rate,
so "0 of 20 twins split" could not have come out otherwise. See d3_relational.py's correction.
"""
import math
import numpy as np

W, N, NTWIN, K, SIGMA, EPS = 0.1, 120, 20, 0.1, 0.05, 0.01
BURN, T, EVERY, NB = 20000, 400000, 4, 20
for seed in (101, 202):
    rng = np.random.default_rng(seed)
    base = rng.uniform(-W / 2, W / 2, N - NTWIN)
    omega = np.concatenate([base, base[:NTWIN]])
    th = rng.uniform(0, 2 * np.pi, N)
    w = np.ones((N, N))
    accW = np.zeros((NB, N, N)); per = T // NB
    for t in range(BURN + T):
        z = np.exp(1j * th)
        th = th + omega + (K / N) * np.imag(np.conj(z) * (w @ z)) + SIGMA * rng.standard_normal(N)
        zz = np.exp(1j * th)
        w += EPS * (np.real(np.outer(zz, np.conj(zz))) - w)
        if t == BURN: th0 = th.copy()
        if t >= BURN and (t - BURN) % EVERY == 0:
            accW[min((t - BURN) // per, NB - 1)] += w
    accW /= (per / EVERY)
    Om = (th - th0) / (T - 1)
    order = np.argsort(Om); lab = np.full(N, -1); c = 0; lab[order[0]] = 0
    for a, b in zip(order[:-1], order[1:]):
        if Om[b] - Om[a] >= 1e-3: c += 1
        lab[b] = c
    sizes = np.bincount(lab)
    split, persistent_rows = 0, 0
    for a in range(NTWIN):
        b = N - NTWIN + a
        diff = accW[:, a, :] - accW[:, b, :]
        ks = [k for k in range(N) if k not in (a, b)]
        z = np.abs(diff[:, ks].mean(0)) / (diff[:, ks].std(0, ddof=1) / math.sqrt(NB))
        pers = [(np.all(diff[:, k] > 0) or np.all(diff[:, k] < 0)) for k in ks]
        if lab[a] != lab[b] and sizes[lab[a]] >= 3 and sizes[lab[b]] >= 3:
            split += 1
        persistent_rows += int(np.any((z > 5) & np.array(pers)))
    print(f"seed {seed}: clusters (>= 3 clocks): {int(np.sum(sizes >= 3))}; twin pairs placed in DIFFERENT clusters: {split} of {NTWIN};"
          f" twin pairs with a link difference > 5 sigma that keeps its sign in all 20 batches: {persistent_rows}")
