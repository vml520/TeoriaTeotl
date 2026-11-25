#!/usr/bin/env python3
"""D3, route 10 -- three polarities on the orientation? Identical clocks on S^1 x S^2 with grown links.

Pre-registration: ../preregs/D3_routes10_11_prereg.md (route 10; registered 2026-11-23, before this script).
Psi_i = e^{i a_i}(c0 1 + c3 n_i.sigma);  O_ij = cos(a_i - a_j)(c0^2 + c3^2 n_i.n_j)/(c0^2 + c3^2).
Coupling energy -(J/N) sum_{i<j} w_ij O_ij; links w_ij += eps (O_ij - w_ij), starting at 0; jitter sigma.
Polarity-aware distance d = sqrt(2 - 2 <O>). Orientation structure: rank of G = <n_i . n_j>.
Standalone. Runtime: a few minutes.

RUN NOTE (2026-11-23, after the run of record; code unchanged): VERDICT FAIL (not three). Polarity forms and persists at
  every setting; the orientations always collapse onto ONE axis (rank 1). At f = 0.75 the geometry is TWO-dimensional:
  d3_handedness_check.py finds four groups, one for each (phase sign, orientation sign), and pair overlaps at +1, +0.5,
  -0.5, -1 only. The overlap separates as O = (1-f)(s_i s_j) + f (s_i t_i)(s_j t_j), so dimension = number of independent
  polarities. f = 0.5: an orientation flip gives O = 0 (no link holds it) -> 1D; f = 1: the two flips are one state -> 1D.
  (The half-vs-half correlation -0.049 at f = 0.5 is computed on nearly constant values, all ~0.95: not meaningful.)
"""
import math

import numpy as np

N, J, SIGMA = 120, 0.1, 0.05
SETTINGS = [(0.5, 0.05), (0.75, 0.05), (1.0, 0.05), (1.0, 0.01)]
BURN, T, EVERY, NB = 20000, 200000, 4, 20


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def run(f, eps, rng):
    c0s, c3s = 1 - f, f
    a = rng.uniform(0, 2 * np.pi, N)
    n = unit(rng.standard_normal((N, 3)))
    w = np.zeros((N, N))
    accO = np.zeros((NB, N, N)); accG = np.zeros((NB, N, N))
    per = T // NB
    for t in range(BURN + T):
        z = np.exp(1j * a)
        Cm = np.real(np.outer(z, np.conj(z)))           # cos(a_i - a_j)
        Sm = np.imag(np.outer(np.conj(z), z))           # sin(a_j - a_i)
        A = c0s + c3s * (n @ n.T)
        a = a + (J / N) * np.sum(w * A * Sm, axis=1) + SIGMA * rng.standard_normal(N)
        g = (J / N) * c3s * ((w * Cm) @ n)
        g -= (g * n).sum(axis=1)[:, None] * n
        xi = SIGMA * rng.standard_normal((N, 3)); xi -= (xi * n).sum(axis=1)[:, None] * n
        n = unit(n + g + xi)
        z = np.exp(1j * a)
        O = np.real(np.outer(z, np.conj(z))) * (c0s + c3s * (n @ n.T))
        w += eps * (O - w)
        if t >= BURN and (t - BURN) % EVERY == 0:
            b = min((t - BURN) // per, NB - 1)
            accO[b] += O; accG[b] += n @ n.T
    accO /= (per / EVERY); accG /= (per / EVERY)
    return accO, accG, w


def main():
    print("D3 route 10 -- three polarities on the orientation?  Prereg: preregs/D3_routes10_11_prereg.md\n")
    off = ~np.eye(N, dtype=bool)
    res = []
    for i, (f, eps) in enumerate(SETTINGS):
        rng = np.random.default_rng(1000 + i)
        accO, accG, w = run(f, eps, rng)
        O = accO.mean(axis=0); G = accG.mean(axis=0)
        print("=" * 100)
        print(f"orientation share f = {f}, eps_w = {eps}  (identical clocks, links start at 0, J = {J}, sigma = {SIGMA})")
        print("=" * 100)
        anti = (O < -0.5) & off; instep = (O > 0.5) & off
        pa = np.all(accO < -0.5, axis=0)[anti].mean() if anti.any() else float("nan")
        pi_ = np.all(accO > 0.5, axis=0)[instep].mean() if instep.any() else float("nan")
        print(f"  G1 polarity: anti relations <O> < -0.5: {anti.sum() // 2} pairs (persistent in all batches: "
              f"{'n/a' if math.isnan(pa) else f'{pa:.3f}'}); in-step <O> > 0.5: {instep.sum() // 2} "
              f"(persistent {'n/a' if math.isnan(pi_) else f'{pi_:.3f}'});  links {w[off].min():+.3f} .. {w[off].max():+.3f}")
        evG = np.sort(np.linalg.eigvalsh(G))[::-1]
        rankG = int(np.sum(evG > 0.05 * evG[0]))
        # persistence of relative orientations: correlation of G between first and second half of the batches
        G1h, G2h = accG[:NB // 2].mean(0)[off], accG[NB // 2:].mean(0)[off]
        persist = np.corrcoef(G1h, G2h)[0, 1]
        print(f"  G2 orientation axes: rank of <n_i.n_j> = {rankG} (eigenvalues " + ", ".join(f"{e:.3g}" for e in evG[:5]) +
              f");  |<n_i.n_j>| median {np.median(np.abs(G[off])):.3f};  half-vs-half correlation of relative orientations {persist:.3f}")
        d = np.sqrt(np.clip(2 - 2 * O, 0, None)); np.fill_diagonal(d, 0.0)
        Jc = np.eye(N) - np.ones((N, N)) / N
        ev = np.sort(np.linalg.eigvalsh(-0.5 * Jc @ (d ** 2) @ Jc))[::-1]
        nsig = int(np.sum(ev > 0.05 * ev[0]))
        rs = np.sort(d[off]); lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
        slope = np.polyfit(np.log(np.linspace(lo, hi, 25)), np.log(np.maximum([np.sum(rs < r) for r in np.linspace(lo, hi, 25)], 1)), 1)[0] \
            if (hi - lo > 1e-6 and lo > 0) else float("nan")
        print(f"  G3 polarity-aware distance: MDS above 5% {nsig} (top five " + ", ".join(f"{e:.3g}" for e in ev[:5]) +
              f"); distances {rs.min():.3f} .. {rs.max():.3f}; correlation dimension [{lo:.3f}, {hi:.3f}]: {slope:.2f}\n")
        res.append(dict(rank=rankG, three=(nsig == 3 and 2.7 <= slope <= 3.3)))
    print("=" * 100)
    print(f"VERDICT route 10: {'PASS' if all(r['three'] for r in res) else 'FAIL'}   orientation-axis rank per setting {[r['rank'] for r in res]}")


if __name__ == "__main__":
    main()
