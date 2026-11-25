#!/usr/bin/env python3
"""D3, route 14 -- gravitational depth: separations between synced and unsynced clocks (Vic's idea).

Pre-registration: ../preregs/D3_route14_prereg.md (registered 2026-11-23, before this script).
Depth (no positions): Phi_i = kappa * mean_j max(w_ij, 0); turning rate dilated to omega0 (1 - Phi_i).
Arm A: route 7's phase clock. Arm B: route 10's clock at f = 0.75 (phase + orientation; two polarities).
Links grow w += eps (O - w) from 0. Polarity-aware distance d = sqrt(2 - 2 <O>).
Standalone. Runtime: a few minutes.

RUN NOTE (2026-11-23, after the run of record; code unchanged): VERDICT FAIL, both arms. Depth (from in-step links, which
  saturate all-or-none) is ONE LEVEL PER GROUP: it labels groups instead of grading separations (arm A: 1, 2, 1 levels;
  strong depth equalises the two groups). Arm B kappa = 0.3 is persistent with correlation dimension 0.66, but
  d3_gravity_check.py shows depth uniform within each group (+-1e-4), within-group phase offsets ~0.002 rad, and no
  depth-offset correlation: the 0.66 comes from a few GRADED BETWEEN-GROUP distances (depth shifts locked offsets),
  not a continuum. Strong depth (kappa = 1) destabilises the relations (persistence 0.77).
"""
import numpy as np

N, SIGMA, W0, EPS, F = 120, 0.05, 0.2, 0.05, 0.75
KAPPAS = [0.1, 0.3, 1.0]
BURN, T = 20000, 200000


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def run(arm, kappa, rng, K=0.1):
    a = rng.uniform(0, 2 * np.pi, N)
    n = unit(rng.standard_normal((N, 3))) if arm == "B" else None
    c0s, c3s = 1 - F, F
    w = np.zeros((N, N))
    acc = [np.zeros((N, N)), np.zeros((N, N))]; cnt = [0, 0]
    phis = np.zeros(N); pc = 0
    for t in range(BURN + T):
        phi = kappa * np.mean(np.maximum(w, 0.0), axis=1)
        z = np.exp(1j * a)
        Sm = np.imag(np.outer(np.conj(z), z))          # sin(a_j - a_i)
        if arm == "A":
            a = a + W0 * (1 - phi) + (K / N) * np.sum(w * Sm, axis=1) + SIGMA * rng.standard_normal(N)
            z = np.exp(1j * a)
            O = np.real(np.outer(z, np.conj(z)))
        else:
            Cm = np.real(np.outer(z, np.conj(z)))
            A = c0s + c3s * (n @ n.T)
            a = a + W0 * (1 - phi) + (K / N) * np.sum(w * A * Sm, axis=1) + SIGMA * rng.standard_normal(N)
            g = (K / N) * c3s * ((w * Cm) @ n); g -= (g * n).sum(1)[:, None] * n
            xi = SIGMA * rng.standard_normal((N, 3)); xi -= (xi * n).sum(1)[:, None] * n
            n = unit(n + g + xi)
            z = np.exp(1j * a)
            O = np.real(np.outer(z, np.conj(z))) * (c0s + c3s * (n @ n.T))
        w += EPS * (O - w)
        if t >= BURN:
            h = 0 if t < BURN + T // 2 else 1
            acc[h] += O; cnt[h] += 1
            phis += phi; pc += 1
    return acc[0] / cnt[0], acc[1] / cnt[1], phis / pc


def analyse(O1, O2, phi, label):
    O = 0.5 * (O1 + O2)
    off = ~np.eye(N, dtype=bool)
    nlev = len(np.unique(np.round(phi / 0.005)))
    d = np.sqrt(np.clip(2 - 2 * O, 0, None)); np.fill_diagonal(d, 0.0)
    Jc = np.eye(N) - np.ones((N, N)) / N
    ev = np.sort(np.linalg.eigvalsh(-0.5 * Jc @ (d ** 2) @ Jc))[::-1]
    rank = int(np.sum(ev > 0.05 * ev[0]))
    rs = np.sort(d[off]); lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
    slope = (np.polyfit(np.log(np.linspace(lo, hi, 25)), np.log(np.maximum([np.sum(rs < r) for r in np.linspace(lo, hi, 25)], 1)), 1)[0]
             if (hi - lo > 1e-6 and lo > 0) else float("nan"))
    persist = float(np.max(np.abs(O1 - O2)[off]))
    vals, cnts = np.unique(np.round(O[off], 1), return_counts=True)
    top = sorted(zip(cnts, vals), reverse=True)[:5]
    print(f"  {label}")
    print(f"    G1 depth: Phi mean {phi.mean():.4f}, spread (std) {phi.std():.4f}, range {phi.min():.4f} .. {phi.max():.4f}; "
          f"distinct levels at 0.005: {nlev}")
    print(f"    G2 rank {rank} (top six " + ", ".join(f"{e:.3g}" for e in ev[:6]) + f"); correlation dimension [{lo:.3f}, {hi:.3f}]: {slope:.2f}; "
          f"persistence {persist:.3f}")
    print("    most common pair overlaps: " + ", ".join(f"{v:+.1f} x{c // 2}" for c, v in top))
    return rank, slope, persist


def main():
    print("D3 route 14 -- gravitational depth.  Prereg: preregs/D3_route14_prereg.md\n")
    res = {"A": [], "B": []}
    for arm, title in (("A", "ARM A  depth alone (phase clock, identical clocks)"),
                       ("B", "ARM B  depth plus two polarities (phase + orientation clock, f = 0.75)")):
        print("=" * 100); print(title); print("=" * 100)
        for i, kappa in enumerate(KAPPAS):
            O1, O2, phi = run(arm, kappa, np.random.default_rng(1400 + 10 * (arm == "B") + i))
            res[arm].append(analyse(O1, O2, phi, f"kappa = {kappa}"))
        print()
    print("=" * 100)
    contA = any(s >= 0.5 and p < 0.1 for r, s, p in res["A"])
    spaceB = all(r == 3 and 2.7 <= s <= 3.3 and p < 0.1 for r, s, p in res["B"])
    skelB = all(r == 3 and p < 0.1 for r, s, p in res["B"])
    print(f"VERDICT arm A: {'CONTINUUM' if contA else 'FAIL'}   (rank, corr dim, persistence) = {[(r, round(s, 2), round(p, 3)) for r, s, p in res['A']]}")
    print(f"VERDICT arm B: {'SPACE' if spaceB else ('SKELETON' if skelB else 'FAIL')}   (rank, corr dim, persistence) = "
          f"{[(r, round(s, 2), round(p, 3)) for r, s, p in res['B']]}")


if __name__ == "__main__":
    main()
