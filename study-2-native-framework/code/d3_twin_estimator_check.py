#!/usr/bin/env python3
"""D3 route 3, second diagnostic for G4 (added 2026-11-23). Is the twin outlier an artefact of the distance's
max over 11 noisy (p,q) estimates near the noise floor? Reruns K = 0.1, sigma = 0.05 with a fresh seed and, for
twin comparisons beyond 5 sigma, reports whether the two twins selected DIFFERENT (p,q) for the same partner.
Standalone; does not replace the run of record."""
import itertools, math
import numpy as np

N, NTWIN, K, SIGMA = 120, 20, 0.1, 0.05
BURN, T, EVERY, NB = 20000, 400000, 4, 20
PQ = [(1, 1), (1, 2), (1, 3), (2, 3), (1, 4), (3, 4)]
rng = np.random.default_rng(11)
base = rng.uniform(0.2, 1.2, N - NTWIN)
omega = np.concatenate([base, base[:NTWIN]])
th = rng.uniform(0, 2 * np.pi, N)
acc = np.zeros((len(PQ), NB, N, N), complex)
per = T // NB
for t in range(BURN + T):
    z = np.exp(1j * th); m = z.mean()
    th = th + omega + K * np.imag(m * np.conj(z)) + SIGMA * rng.standard_normal(N)
    if t >= BURN and (t - BURN) % EVERY == 0:
        b = min((t - BURN) // per, NB - 1)
        for idx, (p, q) in enumerate(PQ):
            acc[idx, b] += np.outer(np.exp(1j * q * th), np.exp(-1j * p * th))
acc /= (per / EVERY)
Hm = np.abs(acc.mean(axis=1)); Hs = np.abs(acc).std(axis=1, ddof=1) / math.sqrt(NB)
Hall = np.concatenate([Hm, np.transpose(Hm[1:], (0, 2, 1))]); Sall = np.concatenate([Hs, np.transpose(Hs[1:], (0, 2, 1))])
best = np.argmax(Hall, axis=0)
Hb = np.take_along_axis(Hall, best[None], 0)[0]; Sb = np.take_along_axis(Sall, best[None], 0)[0]
d = -np.log(Hb); sd = Sb / Hb
nout = ndiff = 0; worst = 0.0; nfloor = 0
for a in range(NTWIN):
    b = N - NTWIN + a
    for k in range(N):
        if k in (a, b): continue
        zz = abs(d[a, k] - d[b, k]) / math.hypot(sd[a, k], sd[b, k])
        worst = max(worst, zz)
        if zz > 5:
            nout += 1
            ndiff += best[a, k] != best[b, k]
            nfloor += min(Hb[a, k] / Sb[a, k], Hb[b, k] / Sb[b, k]) < 10
print(f"twin comparisons beyond 5 sigma: {nout} (worst {worst:.1f} sigma); of these, twins chose DIFFERENT (p,q): {ndiff};"
      f" at H < 10 sigma_H (noise floor): {nfloor}")
# same test restricted to one fixed estimator, (1,1) only:
d1 = -np.log(Hm[0]); s1 = Hs[0] / Hm[0]
w1 = max(abs(d1[a, k] - d1[N - NTWIN + a, k]) / math.hypot(s1[a, k], s1[N - NTWIN + a, k])
         for a in range(NTWIN) for k in range(N) if k not in (a, N - NTWIN + a))
print(f"same twins with the (1,1) coherence alone (no max over p,q): worst {w1:.1f} sigma")
