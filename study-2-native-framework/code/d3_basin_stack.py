#!/usr/bin/env python3
"""D3, routes 18 and 19 -- the tetrahedron's basin; stacked one-dimensional sheets (Vic's question).

Pre-registration: ../preregs/D3_routes17_19_prereg.md (routes 18, 19; registered 2026-11-24, before this script).
Route 18: route 12's frame model at J = 0.3, eps_w = 0.05, links from 0, random frames, N = 120; twelve seeds.
Route 19: route 10's clock at f = 0.75 (phase + orientation, grown links from 0, J = 0.1, eps_w = 0.05, N = 120) with phase
          rates spread over +-0.01 and +-0.02 -- graded sheets inside the polarity groups?
Polarity-aware distance d = sqrt(2 - 2 <O>). Standalone. Runtime: several minutes.

RUN NOTE (2026-11-24, after the run of record; code unchanged):
  Route 18: of 12 random starts, 6 reach all FOUR Klein corners (rank 3) and 6 reach three -- the skeleton FORMS from random
  histories half the time (nothing placed by hand).
  Route 19: FAIL. The sheets ARE graded (within the large groups corr(rate, offset) = 0.96-1.00), but with spread rates the
  relations between sheets are not persistent (1.43, 1.26) and the stack collapses to rank 2 / 1.
"""
import numpy as np

SIGMA = 0.05


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def groups_of(O, thr=0.9, minsize=10):
    n = O.shape[0]
    adj = (O > thr) & ~np.eye(n, dtype=bool)
    lab = -np.ones(n, int); g = 0
    for s in range(n):
        if lab[s] >= 0:
            continue
        st = [s]; lab[s] = g
        while st:
            u = st.pop()
            for v in np.nonzero(adj[u])[0]:
                if lab[v] < 0:
                    lab[v] = g; st.append(v)
        g += 1
    return sorted([int(x) for x in np.bincount(lab) if x >= minsize], reverse=True)


def rank_cd(O):
    n = O.shape[0]; off = ~np.eye(n, dtype=bool)
    d = np.sqrt(np.clip(2 - 2 * O, 0, None)); np.fill_diagonal(d, 0.0)
    Jc = np.eye(n) - np.ones((n, n)) / n
    ev = np.sort(np.linalg.eigvalsh(-0.5 * Jc @ (d ** 2) @ Jc))[::-1]
    rank = int(np.sum(ev > 0.05 * ev[0]))
    rs = np.sort(d[off]); lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
    grid = np.linspace(lo, hi, 25)
    cd = np.polyfit(np.log(grid), np.log(np.maximum([np.sum(rs < r) for r in grid], 1)), 1)[0] if (hi - lo > 1e-6 and lo > 0) else float("nan")
    return rank, cd, ev[:6], lo, hi


def run_frames(rng, N=120, J=0.3, eps=0.05, burn=10000, T=80000):
    q = unit(rng.standard_normal((N, 4))); w = np.zeros((N, N)); acc = np.zeros((N, N)); c = 0
    for t in range(burn + T):
        Q = q @ q.T
        F = (J / N) * ((w * (8.0 / 3.0) * Q) @ q); F -= (F * q).sum(1)[:, None] * q
        xi = SIGMA * rng.standard_normal((N, 4)); xi -= (xi * q).sum(1)[:, None] * q
        q = unit(q + F + xi)
        O = (4 * (q @ q.T) ** 2 - 1) / 3
        w += eps * (O - w)
        if t >= burn + T - 20000:
            acc += O; c += 1
    return acc / c


def run_stack(spread, rng, N=120, J=0.1, eps=0.05, f=0.75, burn=20000, T=200000):
    c0s, c3s = 1 - f, f
    dw = rng.uniform(-spread, spread, N)
    a = rng.uniform(0, 2 * np.pi, N); n = unit(rng.standard_normal((N, 3))); w = np.zeros((N, N))
    acc = [np.zeros((N, N)), np.zeros((N, N))]; cnt = [0, 0]
    accz = np.zeros((N, N), complex); accn = np.zeros((N, N)); m = 0
    for t in range(burn + T):
        z = np.exp(1j * a)
        Cm = np.real(np.outer(z, np.conj(z))); Sm = np.imag(np.outer(np.conj(z), z)); A = c0s + c3s * (n @ n.T)
        a = a + dw + (J / N) * np.sum(w * A * Sm, axis=1) + SIGMA * rng.standard_normal(N)
        g = (J / N) * c3s * ((w * Cm) @ n); g -= (g * n).sum(1)[:, None] * n
        xi = SIGMA * rng.standard_normal((N, 3)); xi -= (xi * n).sum(1)[:, None] * n
        n = unit(n + g + xi)
        z = np.exp(1j * a)
        O = np.real(np.outer(z, np.conj(z))) * (c0s + c3s * (n @ n.T))
        w += eps * (O - w)
        if t >= burn:
            h = 0 if t < burn + T // 2 else 1
            acc[h] += O; cnt[h] += 1
            if (t - burn) % 4 == 0:
                accz += np.outer(z, np.conj(z)); accn += n @ n.T; m += 1
    return acc[0] / cnt[0], acc[1] / cnt[1], accz / m, accn / m, dw


def main():
    print("D3 routes 18 and 19.  Prereg: preregs/D3_routes17_19_prereg.md\n")
    print("=" * 100)
    print("ROUTE 18  the tetrahedron's basin: twelve random starts at J = 0.3 (frames, grown links from 0)")
    print("=" * 100)
    tally = {}
    for s in range(12):
        O = run_frames(np.random.default_rng(1800 + s))
        g = groups_of(O)
        rank = rank_cd(O)[0]
        k = len(g)
        tally[k] = tally.get(k, 0) + 1
        print(f"  seed {s:2d}: corners (groups >= 10 clocks) {k}, sizes {g}; rank {rank}")
    print(f"  => runs reaching 2 / 3 / 4 corners: {tally.get(2, 0)} / {tally.get(3, 0)} / {tally.get(4, 0)} of 12"
          + (f"  (other: { {k: v for k, v in tally.items() if k not in (2, 3, 4)} })" if any(k not in (2, 3, 4) for k in tally) else ""))
    print()
    print("=" * 100)
    print("ROUTE 19  stacked one-dimensional sheets: f = 0.75 clock with spread phase rates (Vic's question)")
    print("=" * 100)
    for i, spread in enumerate([0.01, 0.02]):
        O1, O2, c, G, dw = run_stack(spread, np.random.default_rng(1900 + i))
        O = 0.5 * (O1 + O2)
        ps = np.sign(np.real(c[:, 0])); os_ = np.sign(G[:, 0])
        print(f"  rate spread +-{spread}:")
        keys = sorted(set(zip(ps.astype(int), os_.astype(int))))
        for key in keys:
            idx = np.array([j for j in range(len(ps)) if (int(ps[j]), int(os_[j])) == key])
            if len(idx) < 3:
                continue
            ref = idx[0]
            offs = np.angle(c[idx, ref])                      # within-group offsets relative to a member (no flip)
            r = np.corrcoef(dw[idx], offs)[0, 1] if np.std(offs) > 1e-9 else float("nan")
            print(f"    G1/G2 group (phase sign {key[0]:+d}, orientation sign {key[1]:+d}): {len(idx):3d} clocks; within-group offset spread "
                  f"{np.std(offs):.4f} rad; corr(rate, offset) {r:+.3f}")
        rank, cd, ev, lo, hi = rank_cd(O)
        pers = float(np.max(np.abs(O1 - O2)[~np.eye(len(O), dtype=bool)]))
        verdict = "SPACE" if (rank == 3 and 2.7 <= cd <= 3.3) else ("STACK (three directions, one graded)" if (rank == 3 and cd < 2) else "FAIL")
        print(f"    G3 rank {rank} (top six " + ", ".join(f"{e:.3g}" for e in ev) + f"); correlation dimension [{lo:.3f}, {hi:.3f}]: {cd:.2f}; "
              f"persistence {pers:.3f}  ->  {verdict}")
    print()


if __name__ == "__main__":
    main()
