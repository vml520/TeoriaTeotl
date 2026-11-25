#!/usr/bin/env python3
"""D3, route 5 -- the threshold where turning shows up as points.

Pre-registration: ../preregs/D3_routes456_prereg.md (route 5; registered 2026-11-23, before this script).
Route 1's dynamics (turn + (K/N) sum sin + jitter), K swept over 0 .. 0.15 at N = 50, 100, 200, 400.
Rates uniform over +-0.05, sigma = 0.05. Predicted threshold (continuum noisy Kuramoto): K_c = 0.0647.
Standalone. Runtime: a few minutes.

RUN NOTE (2026-11-23, after the run of record; code unchanged): VERDICT FAIL. G1 PASS -- a sharp threshold at
  K = 0.06-0.07 (r 0.39 -> 0.86 at N = 400), at the predicted K_c = 0.0647. WHY it fails: above threshold the
  whole population (200 clocks) forms ONE point; with no prior relations there is nothing to separate.
"""
import math

import numpy as np

SEED = 20261126
W, SIGMA, KC = 0.1, 0.05, 0.0647
KS = np.round(np.linspace(0, 0.15, 16), 4)
NS = [50, 100, 200, 400]


def order_parameter(N, K, rng, burn=10000, T=30000):
    omega = rng.uniform(-W / 2, W / 2, N)
    th = rng.uniform(0, 2 * np.pi, N)
    acc = 0.0
    for t in range(burn + T):
        z = np.exp(1j * th); m = z.mean()
        th = th + omega + K * np.imag(m * np.conj(z)) + SIGMA * rng.standard_normal(N)
        if t >= burn:
            acc += abs(m)
    return acc / T


def clusters(N, K, rng, burn=20000, T=100000, tol=1e-3):
    omega = rng.uniform(-W / 2, W / 2, N)
    th = rng.uniform(0, 2 * np.pi, N)
    for t in range(burn):
        z = np.exp(1j * th); m = z.mean()
        th = th + omega + K * np.imag(m * np.conj(z)) + SIGMA * rng.standard_normal(N)
    th0 = th.copy()
    for t in range(T):
        z = np.exp(1j * th); m = z.mean()
        th = th + omega + K * np.imag(m * np.conj(z)) + SIGMA * rng.standard_normal(N)
    Om = (th - th0) / T
    order = np.argsort(Om)
    groups, cur = [], [order[0]]
    for a, b in zip(order[:-1], order[1:]):
        if Om[b] - Om[a] < tol:
            cur.append(b)
        else:
            groups.append(cur); cur = [b]
    groups.append(cur)
    big = [g for g in groups if len(g) >= 3]
    return big, N - sum(len(g) for g in big), Om


def main():
    rng = np.random.default_rng(SEED)
    print("D3 route 5 -- the threshold where turning shows up as points.  Prereg: preregs/D3_routes456_prereg.md\n")
    print("=" * 100)
    print(f"G1  a threshold?  time-averaged r = |mean e^(i theta)| vs K, N = {NS}   (predicted K_c = {KC})")
    print("=" * 100)
    R = {}
    print(f"  {'K':>6s} " + " ".join(f"{'r N=' + str(n):>10s}" for n in NS) + "   " + " ".join(f"{'r*sqrtN ' + str(n):>12s}" for n in NS))
    for K in KS:
        for n in NS:
            R[(K, n)] = order_parameter(n, K, rng)
        print(f"  {K:6.3f} " + " ".join(f"{R[(K, n)]:10.4f}" for n in NS) + "   " + " ".join(f"{R[(K, n)] * math.sqrt(n):12.3f}" for n in NS))
    lowk = [R[(0.03, n)] * math.sqrt(n) for n in NS]
    hik = [R[(0.12, n)] for n in NS]
    below_ok = (max(lowk) - min(lowk)) / np.mean(lowk) <= 0.2
    above_ok = (max(hik) - min(hik)) / np.mean(hik) <= 0.1 and min(hik) > 0.3
    kt = next((K for K in KS if R[(K, 400)] > 0.2), None)
    loc_ok = kt is not None and abs(kt - KC) / KC <= 0.3
    print(f"\n  below (K = 0.03): r*sqrtN spread {(max(lowk) - min(lowk)) / np.mean(lowk):.2f} (<= 0.20: {below_ok})")
    print(f"  above (K = 0.12): r spread {(max(hik) - min(hik)) / np.mean(hik):.2f} (<= 0.10) and min r {min(hik):.3f} (> 0.3): {above_ok}")
    print(f"  location (operationalised at run time: first K where r at N = 400 exceeds 0.2): {kt}  vs K_c {KC} "
          f"(within 30%: {loc_ok})")
    g1 = below_ok and above_ok and loc_ok
    print(f"  G1: {'PASS' if g1 else 'FAIL'}\n")

    print("=" * 100)
    print("G2  how many points?  frequency clusters (>= 3 clocks, mean rates within 1e-3) at N = 200")
    print("=" * 100)
    npoints = {}
    for K in (0.12, 0.30):
        big, drift, Om = clusters(200, K, rng)
        npoints[K] = len(big)
        sizes = sorted((len(g) for g in big), reverse=True)
        print(f"  K = {K}: points (clusters) = {len(big)}, sizes {sizes[:6]}{' ...' if len(sizes) > 6 else ''}; clocks left drifting: {drift}")
    print()
    print("=" * 100)
    print("G3  separations between points")
    print("=" * 100)
    multi = any(v >= 2 for v in npoints.values())
    if not multi:
        print("  one point at each coupling: there are no two points to separate -> no space can be built here")
    print()
    print("=" * 100)
    print(f"VERDICT: {'FAIL' if not multi else 'needs G3'}   G1 threshold {'PASS' if g1 else 'FAIL'}   points: {npoints}")
    if not multi:
        print("  WHY: the threshold exists (the synchronising transition), but a population with no prior relations")
        print("  condenses into ONE point. Many points need the turnings to be partitioned -- a relation.")


if __name__ == "__main__":
    main()
