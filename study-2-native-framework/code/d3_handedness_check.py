#!/usr/bin/env python3
"""D3 route 10, diagnostic (added 2026-11-23, after the run of record d3_handedness_out.txt).

At orientation share f = 0.75 the run of record gave a TWO-dimensional geometry (MDS eigenvalues 80.4, 28.9). Reading
to be checked: two INDEPENDENT polarities (phase sign and orientation sign), so the pair overlap
O = cos(da)(c0^2 + c3^2 n.n) takes four values (+1, -1, -0.5, +0.5) and the clocks form four groups (a square).
Fresh seeds; reports the distribution of <O> over pairs and the groups. Standalone; does not replace the record.
FIX (same day, before this version's run): the first version averaged n_i (n_i . n_0), which loses the orientation sign
(-n_0 times -1 = n_0), so its group count was wrong; this version averages n_i . n_0 and cos(a_i - a_0) directly.
"""
import numpy as np

N, J, SIGMA, F, EPS = 120, 0.1, 0.05, 0.75, 0.05
BURN, T = 20000, 100000
unit = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)
for seed in (31, 32):
    rng = np.random.default_rng(seed)
    c0s, c3s = 1 - F, F
    a = rng.uniform(0, 2 * np.pi, N); n = unit(rng.standard_normal((N, 3))); w = np.zeros((N, N))
    accO = np.zeros((N, N)); accs = np.zeros(N); accn = np.zeros(N); cnt = 0
    for t in range(BURN + T):
        z = np.exp(1j * a)
        Cm = np.real(np.outer(z, np.conj(z))); Sm = np.imag(np.outer(np.conj(z), z)); A = c0s + c3s * (n @ n.T)
        a = a + (J / N) * np.sum(w * A * Sm, axis=1) + SIGMA * rng.standard_normal(N)
        g = (J / N) * c3s * ((w * Cm) @ n); g -= (g * n).sum(1)[:, None] * n
        xi = SIGMA * rng.standard_normal((N, 3)); xi -= (xi * n).sum(1)[:, None] * n
        n = unit(n + g + xi)
        z = np.exp(1j * a); O = np.real(np.outer(z, np.conj(z))) * (c0s + c3s * (n @ n.T)); w += EPS * (O - w)
        if t >= BURN:
            accO += O; cnt += 1
            # relative to clock 0: phase difference and orientation sign
            accs += np.real(z * np.conj(z[0])); accn += n @ n[0]
    O = accO / cnt
    vals = O[~np.eye(N, dtype=bool)]
    hist = {v: int(np.sum(np.abs(vals - v) < 0.15)) // 2 for v in (1.0, 0.5, 0.0, -0.5, -1.0)}
    ph = np.sign(accs / cnt); ori = np.sign(accn / cnt)
    groups = {}
    for i in range(N):
        groups[(int(ph[i]), int(ori[i]))] = groups.get((int(ph[i]), int(ori[i])), 0) + 1
    print(f"seed {seed}: pairs with <O> near +1 / +0.5 / 0 / -0.5 / -1: {hist[1.0]} / {hist[0.5]} / {hist[0.0]} / {hist[-0.5]} / {hist[-1.0]}"
          f" (of {N * (N - 1) // 2});  groups by (phase sign, orientation sign) relative to clock 0: {groups}")
