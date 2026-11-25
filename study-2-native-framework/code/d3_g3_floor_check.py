#!/usr/bin/env python3
"""D3 route 1, diagnostic for G3 (added 2026-11-23, after the run of record d3_syncing_out.txt).

In the run of record one twin comparison (of 2360) at setting (K, sigma) = (0.03, 0.10) sat at 5.2 sigma.
This reruns that setting with fresh seeds and twice the length, and reports where the worst twin difference
falls relative to the noise floor of |<e^{i(th_i - th_j)}>|. It does not replace the run of record.
"""
import math
import numpy as np

# --- copied unchanged from d3_syncing.py so this script stands alone (no local imports; code/README rule) ---
class d3:
    W, N, NTWIN = 0.1, 120, 20
    BURN, EVERY, NB = 20000, 4, 20

    @staticmethod
    def run_population(omega, K, sigma, rng, T=400000):
        n = len(omega)
        th = rng.uniform(0, 2 * np.pi, n)
        acc = np.zeros((d3.NB, n, n), complex)
        per = T // d3.NB
        for t in range(d3.BURN + T):
            z = np.exp(1j * th)
            m = z.mean()
            th = th + omega + K * np.imag(m * np.conj(z)) + sigma * rng.standard_normal(n)
            if t >= d3.BURN and (t - d3.BURN) % d3.EVERY == 0:
                b = min((t - d3.BURN) // per, d3.NB - 1)
                acc[b] += np.outer(z, np.conj(z))
        acc /= (per / d3.EVERY)
        Cb = np.abs(acc)
        Cm = np.abs(acc.mean(axis=0))
        Cs = Cb.std(axis=0, ddof=1) / math.sqrt(d3.NB)
        return Cm, Cs
# --- end of copy (edited 2026-11-23 to remove the local import; behaviour unchanged) ---

K, sigma = 0.03, 0.10
for seed in (1, 2):
    rng = np.random.default_rng(seed)
    base = rng.uniform(-d3.W / 2, d3.W / 2, d3.N - d3.NTWIN)
    omega = np.concatenate([base, base[:d3.NTWIN]])
    Cm, Cs = d3.run_population(omega, K, sigma, rng, T=800_000)
    worst = (0.0, None)
    nfloor = nall = 0
    for a in range(d3.NTWIN):
        b = d3.N - d3.NTWIN + a
        for k in range(d3.N):
            if k in (a, b):
                continue
            da, db = -math.log(Cm[a, k]), -math.log(Cm[b, k])
            s = math.hypot(Cs[a, k] / Cm[a, k], Cs[b, k] / Cm[b, k])
            z = abs(da - db) / s
            nall += 1
            floor = min(Cm[a, k] / Cs[a, k], Cm[b, k] / Cs[b, k]) < 3
            nfloor += floor
            if z > worst[0]:
                worst = (z, (Cm[a, k] / Cs[a, k], Cm[b, k] / Cs[b, k]))
    print(f"seed {seed}: worst twin difference {worst[0]:.1f} sigma, where C/sigma_C = {worst[1][0]:.1f} and {worst[1][1]:.1f};"
          f" comparisons with C within 3 sigma_C of zero: {nfloor} of {nall}")
