#!/usr/bin/env python3
"""D3, routes 15 and 16 -- graded depth from graded relations; is the Klein tetrahedron stable once reached?

Pre-registration: ../preregs/D3_routes15_16_prereg.md (registered 2026-11-24, before this script).
Route 15: route 5's mean-field population (N = 200, fixed links) with depth Phi_i = kappa * a_i, a_i a running (2000-tick)
          estimate of |<e^{i(theta_i - psi)}>|; turning dilated to (omega0 + dw_i)(1 - Phi_i). Controls at kappa = 0.
Route 16: route 12's frame clocks started at the four Klein frames (30 each, perturbed 0.05); links start at the state's own
          overlaps (arm i) or at 0 (arm ii). Stability, not formation.
Polarity-aware distance d = sqrt(2 - 2 <O>). Standalone. Runtime: a few minutes.

RUN NOTE (2026-11-24, after the run of record; code unchanged):
  Route 15 CONTINUUM (registered rule) -- but ONE-dimensional and inherited from the rates: at kappa = 0 the locked offsets
  trace an arc (sin phi ~ dw/Kr), correlation dimension 1.04 / 1.10, persistent. Gravity (kappa = 0.5) makes depth uniform
  (0.495), compresses the rate spread, tightens locking, rank 2 -> 1; its correlation dimension 1.6-1.7 is over a tiny
  distance range (0.18-0.33) where jitter inflates it -- not counted.
  Route 16 UNSTABLE (registered rule) -- but at J = 0.3 the Klein tetrahedron is STABLE in both arms: four groups of 30 in
  both halves, rank 3 with three EQUAL eigenvalues (38.2), persistence 0.001, even with links regrown from 0. At J = 0.1 it
  melts. The start was put in by hand; the correlation dimension is degenerate for four tight corners.
"""
import numpy as np

SIGMA = 0.05


def geometry(Ofirst, Osecond, label, extra=""):
    O = 0.5 * (Ofirst + Osecond)
    n = O.shape[0]
    off = ~np.eye(n, dtype=bool)
    d = np.sqrt(np.clip(2 - 2 * O, 0, None)); np.fill_diagonal(d, 0.0)
    Jc = np.eye(n) - np.ones((n, n)) / n
    ev = np.sort(np.linalg.eigvalsh(-0.5 * Jc @ (d ** 2) @ Jc))[::-1]
    rank = int(np.sum(ev > 0.05 * ev[0]))
    rs = np.sort(d[off]); lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
    grid = np.linspace(lo, hi, 25)
    slope = np.polyfit(np.log(grid), np.log(np.maximum([np.sum(rs < r) for r in grid], 1)), 1)[0] if (hi - lo > 1e-6 and lo > 0) else float("nan")
    persist = float(np.max(np.abs(Ofirst - Osecond)[off]))
    print(f"  {label}{extra}")
    print(f"    rank {rank} (top six " + ", ".join(f"{e:.3g}" for e in ev[:6]) + f"); correlation dimension [{lo:.3f}, {hi:.3f}]: {slope:.2f}; "
          f"persistence {persist:.3f}")
    return rank, slope, persist


# ------------------------------------------------------------------ route 15
def run15(K, kappa, rng, N=200, w0=0.2, burn=20000, T=200000, tau=2000.0):
    dw = rng.uniform(-0.05, 0.05, N)
    th = rng.uniform(0, 2 * np.pi, N)
    a_est = np.zeros(N, complex)
    acc = [np.zeros((N, N), complex), np.zeros((N, N), complex)]; cnt = [0, 0]
    a_hist = []
    for t in range(burn + T):
        z = np.exp(1j * th); m = z.mean()
        psi = m / max(abs(m), 1e-12)
        a_est += (z * np.conj(psi) - a_est) / tau
        phi = kappa * np.abs(a_est)
        th = th + (w0 + dw) * (1 - phi) + K * np.imag(m * np.conj(z)) + SIGMA * rng.standard_normal(N)
        if t >= burn and (t - burn) % 4 == 0:
            z = np.exp(1j * th); h = 0 if t < burn + T // 2 else 1
            acc[h] += np.outer(z, np.conj(z)); cnt[h] += 1
            a_hist.append(np.abs(a_est).copy())
    c1, c2 = acc[0] / cnt[0], acc[1] / cnt[1]
    a = np.mean(a_hist, axis=0)
    return np.real(c1), np.real(c2), a, kappa * a


# ------------------------------------------------------------------ route 16
def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def run16(J, eps, links_from_state, rng, per=30, burn=0, T=150000):
    base = np.eye(4)                      # I, Rx(pi), Ry(pi), Rz(pi) as quaternions
    q = unit(np.repeat(base, per, axis=0) + 0.05 * rng.standard_normal((4 * per, 4)))
    N = len(q)
    O0 = (4 * (q @ q.T) ** 2 - 1) / 3
    w = O0.copy() if links_from_state else np.zeros((N, N))
    acc = [np.zeros((N, N)), np.zeros((N, N))]; cnt = [0, 0]
    groups_half = [None, None]
    for t in range(burn + T):
        Q = q @ q.T
        F = (J / N) * ((w * (8.0 / 3.0) * Q) @ q); F -= (F * q).sum(1)[:, None] * q
        xi = SIGMA * rng.standard_normal((N, 4)); xi -= (xi * q).sum(1)[:, None] * q
        q = unit(q + F + xi)
        O = (4 * (q @ q.T) ** 2 - 1) / 3
        w += eps * (O - w)
        if t >= burn:
            h = 0 if t < burn + T // 2 else 1
            acc[h] += O; cnt[h] += 1
    O1, O2 = acc[0] / cnt[0], acc[1] / cnt[1]
    for h, Oh in enumerate((O1, O2)):
        adj = (Oh > 0.9) & ~np.eye(N, dtype=bool)
        lab = -np.ones(N, int); g = 0
        for s in range(N):
            if lab[s] >= 0:
                continue
            st = [s]; lab[s] = g
            while st:
                u = st.pop()
                for v in np.nonzero(adj[u])[0]:
                    if lab[v] < 0:
                        lab[v] = g; st.append(v)
            g += 1
        sizes = sorted(np.bincount(lab), reverse=True)
        groups_half[h] = [s for s in sizes if s >= 10]
    return O1, O2, groups_half


def main():
    print("D3 routes 15 and 16.  Prereg: preregs/D3_routes15_16_prereg.md\n")
    print("=" * 100)
    print("ROUTE 15  graded depth from graded relations (partial sync just above the threshold; kappa = 0 are controls)")
    print("=" * 100)
    r15 = {}
    for i, (K, kappa) in enumerate([(0.07, 0.0), (0.07, 0.5), (0.10, 0.0), (0.10, 0.5)]):
        c1, c2, a, phi = run15(K, kappa, np.random.default_rng(1500 + i))
        extra = (f"\n    G1 locking strength a: range {a.min():.3f} .. {a.max():.3f}, std {a.std():.3f}, distinct levels at 0.005: "
                 f"{len(np.unique(np.round(a / 0.005)))};  depth Phi range {phi.min():.3f} .. {phi.max():.3f}")
        r15[(K, kappa)] = geometry(c1, c2, f"K = {K}, kappa = {kappa}", extra)
    print()
    print("  G3 does gravity add anything?  (rank, correlation dimension) with kappa = 0.5 vs kappa = 0:")
    for K in (0.07, 0.10):
        print(f"    K = {K}: kappa 0 -> {r15[(K, 0.0)][:2]}   kappa 0.5 -> {r15[(K, 0.5)][:2]}")
    print()
    print("=" * 100)
    print("ROUTE 16  is the Klein tetrahedron stable once reached?  (started at the four Klein frames: put in by hand)")
    print("=" * 100)
    r16 = []
    for i, (links, J, eps) in enumerate([(True, 0.1, 0.05), (True, 0.3, 0.05), (False, 0.1, 0.05), (False, 0.3, 0.05)]):
        O1, O2, gh = run16(J, eps, links, np.random.default_rng(1600 + i))
        r = geometry(O1, O2, f"arm ({'i' if links else 'ii'}) links start {'at the state' if links else 'at 0'}, J = {J}, eps_w = {eps}",
                     f"\n    G1 groups (>= 10 clocks): first half {gh[0]}, second half {gh[1]}")
        r16.append((len(gh[0]) == 4 and len(gh[1]) == 4 and r[0] == 3, r))
    print()
    print("=" * 100)
    cont = any(s >= 0.5 and p < 0.1 for (r, s, p) in r15.values())
    space = all(r == 3 and 2.7 <= s <= 3.3 and p < 0.1 for (r, s, p) in r15.values())
    print(f"VERDICT route 15: {'SPACE' if space else ('CONTINUUM' if cont else 'FAIL')}   "
          + "  ".join(f"(K={k[0]},kappa={k[1]}): rank {v[0]}, cd {v[1]:.2f}, pers {v[2]:.3f}" for k, v in r15.items()))
    print(f"VERDICT route 16: {'STABLE' if all(x[0] for x in r16) else 'UNSTABLE'}   per setting: {[x[0] for x in r16]}")


if __name__ == "__main__":
    main()
