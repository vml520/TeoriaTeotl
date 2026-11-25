#!/usr/bin/env python3
"""D3 route 3, diagnostic for G4 (added 2026-11-23, after the run of record d3_resonance_out.txt).

At K = 0.1, sigma = 0.05 the run of record found twin clocks (equal rates) differing beyond 5 sigma in 6
comparisons (worst 7.8 sigma). Question: a fluctuation, or twins sitting in DIFFERENT persistent states
(one locked to the common field, one not) for the whole run? This reruns that setting with a fresh seed and,
for each twin pair, compares each twin's 1:1 coherence with the common field batch by batch (20 batches).
Standalone; does not replace the run of record.
"""
import math
import numpy as np

N, NTWIN, K, SIGMA = 120, 20, 0.1, 0.05
BURN, T, EVERY, NB = 20000, 400000, 4, 20
rng = np.random.default_rng(7)
base = rng.uniform(0.2, 1.2, N - NTWIN)
omega = np.concatenate([base, base[:NTWIN]])
th = rng.uniform(0, 2 * np.pi, N)
lock = np.zeros((NB, N), complex)                 # per batch <e^{i(theta_i - psi)}>, psi = phase of the common field
pair = np.zeros((NB, N, N), complex)
per = T // NB
for t in range(BURN + T):
    z = np.exp(1j * th)
    m = z.mean()
    th = th + omega + K * np.imag(m * np.conj(z)) + SIGMA * rng.standard_normal(N)
    if t >= BURN and (t - BURN) % EVERY == 0:
        b = min((t - BURN) // per, NB - 1)
        lock[b] += z * np.conj(m) / max(abs(m), 1e-12)
        pair[b] += np.outer(z, np.conj(z))
lock = np.abs(lock / (per / EVERY))               # per batch, per clock: how locked to the common field
pair = np.abs(pair / (per / EVERY))
print(f"common field |mean e^(i theta)| over the run: about {np.mean(np.abs(np.exp(1j*th).mean())):.3f} (last tick)")
print("twin pairs whose lock to the common field differs, batch by batch (L_a, L_b = mean over batches; 'same sign in all"
      " 20 batches' = persistent):")
rows = []
for a in range(NTWIN):
    b = N - NTWIN + a
    diff = lock[:, a] - lock[:, b]
    se = diff.std(ddof=1) / math.sqrt(NB)
    z = diff.mean() / se if se > 0 else 0.0
    persistent = bool(np.all(diff > 0) or np.all(diff < 0))
    rows.append((abs(z), a, b, lock[:, a].mean(), lock[:, b].mean(), persistent, omega[a]))
rows.sort(reverse=True)
for zz, a, b, La, Lb, pers, w in rows[:6]:
    print(f"  twins ({a:3d},{b:3d}) rate {w:.4f}: L_a = {La:.3f}  L_b = {Lb:.3f}  difference {zz:5.1f} sigma  "
          f"{'PERSISTENT (same sign in all 20 batches)' if pers else 'changes sign across batches'}")
npers = sum(1 for r in rows if r[0] > 5 and r[5])
print(f"=> twin pairs differing beyond 5 sigma AND persistent across all batches: {npers} of {NTWIN}")
