#!/usr/bin/env python3
"""D3 route 14, diagnostic (added 2026-11-23, after the run of record d3_gravity_out.txt).

Arm B at kappa = 0.3 gave a persistent geometry with correlation dimension 0.66 (above plain corners' 0.13-0.17) and
overlaps +-0.9 / +-0.4 instead of route 10's +-1 / +-0.5. Question: does DEPTH grade the separations (a clock's phase
offset from its group tracks its depth), or is the spread just jitter? Same model, seed 1411 (the run of record's),
plus a control with kappa = 0 (no depth). Standalone; does not replace the record.
NOTE (after its run): the large "phase-offset spread within group" printed for groups with phase sign -1 (0.95-1.88 rad,
in BOTH runs, with and without depth) is a wrapping artefact of this estimator (it flips those offsets to near +-pi);
the real within-group spreads are the small ones (0.0016-0.0030 rad).
"""
import numpy as np

N, SIGMA, W0, EPS, F, K = 120, 0.05, 0.2, 0.05, 0.75, 0.1
BURN, T = 20000, 200000
unit = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)
for kappa, seed in ((0.3, 1411), (0.0, 1411)):
    rng = np.random.default_rng(seed)
    a = rng.uniform(0, 2 * np.pi, N); n = unit(rng.standard_normal((N, 3))); c0s, c3s = 1 - F, F
    w = np.zeros((N, N)); accz = np.zeros((N, N), complex); accphi = np.zeros(N); accn = np.zeros((N, N)); cnt = 0
    for t in range(BURN + T):
        phi = kappa * np.mean(np.maximum(w, 0.0), axis=1)
        z = np.exp(1j * a); Cm = np.real(np.outer(z, np.conj(z))); Sm = np.imag(np.outer(np.conj(z), z)); A = c0s + c3s * (n @ n.T)
        a = a + W0 * (1 - phi) + (K / N) * np.sum(w * A * Sm, axis=1) + SIGMA * rng.standard_normal(N)
        g = (K / N) * c3s * ((w * Cm) @ n); g -= (g * n).sum(1)[:, None] * n
        xi = SIGMA * rng.standard_normal((N, 3)); xi -= (xi * n).sum(1)[:, None] * n
        n = unit(n + g + xi)
        z = np.exp(1j * a); O = np.real(np.outer(z, np.conj(z))) * (c0s + c3s * (n @ n.T)); w += EPS * (O - w)
        if t >= BURN:
            accz += np.outer(z, np.conj(z)); accphi += phi; accn += n @ n.T; cnt += 1
    c = accz / cnt; phi = accphi / cnt; G = accn / cnt
    ps = np.sign(np.real(c[:, 0])); os_ = np.sign(G[:, 0])
    rows = []
    for key in sorted(set(zip(ps, os_))):
        idx = [i for i in range(N) if (ps[i], os_[i]) == key]
        if len(idx) < 3:
            continue
        ref = idx[0]
        off = np.angle(c[idx, ref] * (1 if key[0] > 0 else -1) / max(abs(np.mean(c[idx, ref])), 1e-12))
        r = np.corrcoef(phi[idx], off)[0, 1] if np.std(off) > 1e-9 and np.std(phi[idx]) > 1e-12 else float("nan")
        rows.append((key, len(idx), phi[idx].mean(), phi[idx].std(), np.std(off), r))
    print(f"kappa = {kappa}:")
    for key, sz, pm, psd, osd, r in rows:
        print(f"   group (phase sign {int(key[0]):+d}, orientation sign {int(key[1]):+d}): {sz:3d} clocks; depth {pm:.4f} +- {psd:.4f};"
              f" phase-offset spread within group {osd:.4f} rad; corr(depth, offset) = {r:+.3f}")
    gm = {key: phi[[i for i in range(N) if (ps[i], os_[i]) == key]].mean() for key, *_ in rows}
    print(f"   depth differs between groups by up to {max(gm.values()) - min(gm.values()):.4f}")
