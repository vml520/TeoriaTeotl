#!/usr/bin/env python3
"""D3, routes 20 and 21 -- vector rates with the jitter floor removed; frames with vector rates and grown links.

Pre-registration: ../preregs/D3_routes20_21_prereg.md (registered 2026-11-24, before this script).
Signal rank = embedding eigenvalues above 2 x the largest eigenvalue of an identical-rate floor control.
Continuum = correlation dimension of the clocks' signal-subspace coordinates, calibrated on uniform segment / disk / ball.
Usage: python3 d3_vector_floor.py 20   or   python3 d3_vector_floor.py 21
Standalone. Runtime: several minutes per route.

RUN NOTE (2026-11-24, after the runs of record; code unchanged):
  Route 20 PASS (TIED to SO(3)'s generators) at all three settings: vector rates give signal rank 3 (e.g. 0.39 / 0.333 /
  0.219 vs floor 0.047) and a signal-subspace dimension 1.92 / 1.98 / 1.99 against the calibrated ball 1.96 (disk 1.45);
  scalar rates give rank 1 and 0.83-0.88 (segment 0.87). Caveats: the estimator reads a true 3D ball of 120 points as 1.96,
  so the registered calibration is what makes the 3 count; the three come from the frame's rotation directions and from
  rates spread over all axes (a planar spread would give 2); SO(3) is the trace-penalising variant's vacuum, not the present
  form's; persistence was not measured in route 20 (route 17's equivalent runs: 0.001-0.002).
  Route 21 SKELETON: four Klein corners in 3 of 4 runs (global rank 3); within the largest corner the offsets are graded by
  rate (R^2 0.53-0.99) but below the registered 2x-floor threshold at J = 0.3 -- post hoc, not counted.
"""
import sys

import numpy as np

N = 120


def qmul(a, b):
    w1, x1, y1, z1 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    w2, x2, y2, z2 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2, w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
                     w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2, w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2], axis=-1)


def rotq(v):
    ang = np.linalg.norm(v, axis=-1, keepdims=True)
    return np.concatenate([np.cos(ang / 2), (v / np.maximum(ang, 1e-15)) * np.sin(ang / 2)], axis=-1)


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def rates(kind, R, rng, n):
    if kind == "V":
        return unit(rng.standard_normal((n, 3))) * (R * rng.uniform(0, 1, n) ** (1 / 3))[:, None]
    if kind == "S":
        u = np.zeros((n, 3)); u[:, 2] = rng.uniform(-R, R, n); return u
    return np.zeros((n, 3))


def run(du, J, sigma, rng, grown=False, eps=0.05, burn=20000, T=100000):
    n = len(du)
    step = rotq(du + np.array([0.0, 0.0, 0.2]))
    q = unit(rng.standard_normal((n, 4)))
    w = np.zeros((n, n)) if grown else np.ones((n, n))
    acc = np.zeros((n, n)); c = 0
    for t in range(burn + T):
        q = unit(qmul(step, q))
        Qm = q @ q.T
        F = (J / n) * ((w * (8.0 / 3.0) * Qm) @ q); F -= (F * q).sum(1)[:, None] * q
        xi = sigma * rng.standard_normal((n, 4)); xi -= (xi * q).sum(1)[:, None] * q
        q = unit(q + F + xi)
        if grown:
            O = (4 * (q @ q.T) ** 2 - 1) / 3
            w += eps * (O - w)
        if t >= burn and (t - burn) % 4 == 0:
            acc += (4 * (q @ q.T) ** 2 - 1) / 3; c += 1
    return acc / c, q


def embed(O):
    n = O.shape[0]
    d2 = np.clip(2 - 2 * O, 0, None); np.fill_diagonal(d2, 0.0)
    Jc = np.eye(n) - np.ones((n, n)) / n
    ev, vec = np.linalg.eigh(-0.5 * Jc @ d2 @ Jc)
    order = np.argsort(ev)[::-1]
    return ev[order], vec[:, order]


def corr_dim(X):
    n = len(X)
    D = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(-1))
    rs = np.sort(D[np.triu_indices(n, 1)])
    lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
    if hi - lo < 1e-12 or lo <= 0:
        return float("nan")
    grid = np.linspace(lo, hi, 25)
    return float(np.polyfit(np.log(grid), np.log(np.maximum([np.sum(rs < r) for r in grid], 1)), 1)[0])


def calibrate(n, rng):
    seg = rng.uniform(-1, 1, (n, 1))
    disk = unit(rng.standard_normal((n, 2))) * np.sqrt(rng.uniform(0, 1, n))[:, None]
    ball = unit(rng.standard_normal((n, 3))) * (rng.uniform(0, 1, n) ** (1 / 3))[:, None]
    return [np.mean([corr_dim(x) for x in (seg, rng.uniform(-1, 1, (n, 1)))]),
            np.mean([corr_dim(x) for x in (disk, unit(rng.standard_normal((n, 2))) * np.sqrt(rng.uniform(0, 1, n))[:, None])]),
            np.mean([corr_dim(x) for x in (ball, unit(rng.standard_normal((n, 3))) * (rng.uniform(0, 1, n) ** (1 / 3))[:, None])])]


def signal(O, floor):
    ev, vec = embed(O)
    k = int(np.sum(ev > 2 * floor))
    if k == 0:
        return 0, float("nan"), ev[:5]
    X = vec[:, :k] * np.sqrt(np.maximum(ev[:k], 0))
    return k, corr_dim(X), ev[:5]


def counts_as_3(cd, c):
    return abs(cd - c[2]) <= 0.3 and abs(cd - c[1]) > 0.3


def route20():
    rng = np.random.default_rng(2000)
    c = calibrate(N, rng)
    print(f"calibration (N = {N}): segment {c[0]:.2f}, disk {c[1]:.2f}, ball {c[2]:.2f}\n")
    ok = True
    for i, (J, R, sig) in enumerate([(0.1, 0.05, 0.05), (0.15, 0.06, 0.05), (0.1, 0.05, 0.02)]):
        Of, _ = run(rates("0", R, rng, N), J, sig, np.random.default_rng(2010 + i))
        floor = embed(Of)[0][0]
        res = {}
        for kind in ("V", "S"):
            O, _ = run(rates(kind, R, np.random.default_rng(2020 + 10 * i + (kind == "S")), N), J, sig, np.random.default_rng(2030 + 10 * i + (kind == "S")))
            res[kind] = signal(O, floor)
        v, s = res["V"], res["S"]
        good = v[0] == 3 and counts_as_3(v[1], c) and s[0] == 1
        ok &= good
        print(f"J = {J}, R = {R}, sigma = {sig}: floor {floor:.4f}")
        print(f"   vector: signal rank {v[0]}, signal-subspace dimension {v[1]:.2f}  (top five " + ", ".join(f"{e:.3g}" for e in v[2]) + ")")
        print(f"   scalar: signal rank {s[0]}, signal-subspace dimension {s[1]:.2f}  (top five " + ", ".join(f"{e:.3g}" for e in s[2]) + ")")
        print(f"   -> {'vector 3 / scalar 1' if good else 'not as predicted'}\n")
    print(f"VERDICT route 20: {'PASS (TIED to SO(3) generators)' if ok else 'FAIL'}")


def corners(O, thr=0.9, minsize=10):
    n = O.shape[0]; adj = (O > thr) & ~np.eye(n, dtype=bool)
    lab = -np.ones(n, int); g = 0
    for s0 in range(n):
        if lab[s0] >= 0:
            continue
        st = [s0]; lab[s0] = g
        while st:
            u = st.pop()
            for v in np.nonzero(adj[u])[0]:
                if lab[v] < 0:
                    lab[v] = g; st.append(v)
        g += 1
    groups = [np.nonzero(lab == k)[0] for k in range(g)]
    return sorted([x for x in groups if len(x) >= minsize], key=len, reverse=True)


def route21():
    rng = np.random.default_rng(2100)
    c = calibrate(40, rng)
    print(f"calibration for a corner-sized set (N = 40): segment {c[0]:.2f}, disk {c[1]:.2f}, ball {c[2]:.2f}\n")
    best = "FAIL"
    for seed in (0, 1):
        Of, _ = run(rates("0", 0.0, rng, N), 0.3, 0.05, np.random.default_rng(2110 + seed), grown=True)
        cf = corners(Of)
        floor_c = embed(Of[np.ix_(cf[0], cf[0])])[0][0] if cf else float("nan")
        print(f"seed {seed}: floor run (R = 0): corners {[len(x) for x in cf]}; largest-corner floor {floor_c:.4f}")
        for R in (0.01, 0.02):
            du = rates("V", R, np.random.default_rng(2120 + 10 * seed + int(R * 100)), N)
            O, q = run(du, 0.3, 0.05, np.random.default_rng(2110 + seed), grown=True)
            cs = corners(O)
            grank = int(np.sum(embed(O)[0] > 0.05 * embed(O)[0][0]))
            line = f"   R = {R}: G1 corners {[len(x) for x in cs]}, global rank {grank}"
            if cs and not np.isnan(floor_c):
                idx = cs[0]
                k, cd, ev = signal(O[np.ix_(idx, idx)], floor_c)
                # G3: offsets (embedding coordinates within the corner) vs rate vectors (best linear fit R^2)
                evc, vecc = embed(O[np.ix_(idx, idx)])
                X = vecc[:, :3] * np.sqrt(np.maximum(evc[:3], 0))
                Y = du[idx]
                A = np.c_[Y, np.ones(len(idx))]
                r2 = [1 - np.sum((X[:, j] - A @ np.linalg.lstsq(A, X[:, j], rcond=None)[0]) ** 2) / max(np.sum((X[:, j] - X[:, j].mean()) ** 2), 1e-30)
                      for j in range(3)]
                graded = np.mean(r2) > 0.25
                line += (f"; largest corner ({len(idx)} clocks): signal rank {k}, signal-subspace dimension {cd:.2f}; "
                         f"rate explains offsets R^2 = {', '.join(f'{x:.2f}' for x in r2)}")
                if len(cs) >= 4 and k == 3 and counts_as_3(cd, c) and graded:
                    best = "SPACE (TIED)"
                elif len(cs) >= 4 and best == "FAIL":
                    best = "SKELETON"
            print(line)
        print()
    print(f"VERDICT route 21: {best}")


if __name__ == "__main__":
    print("D3 routes 20 and 21.  Prereg: preregs/D3_routes20_21_prereg.md\n")
    if sys.argv[1:] == ["20"]:
        print("=" * 100); print("ROUTE 20  vector rates, floor removed"); print("=" * 100); route20()
    else:
        print("=" * 100); print("ROUTE 21  frames with vector rates and grown links"); print("=" * 100); route21()
