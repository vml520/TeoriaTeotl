#!/usr/bin/env python3
"""D3, route 2 -- the clock's orientation as a second difference (free vs pinned).

Pre-registration: ../preregs/D3_route2_prereg.md (registered 2026-11-23, before this script).
Clocks on the vacuum manifold S^1 x S^2:  Psi_i = e^{i a_i} (c0 1 + c3 n_i . sigma),  c0^2 = c3^2 = 1/2.
Coupling (every pair alike): |Psi_i - Psi_j|^2 ~ 1 - cos(a_i - a_j)(c0^2 + c3^2 n_i.n_j), scaled J/N.
Each tick: phase turns by omega_i; phase and orientation move downhill on the coupling; both jitter by sigma.
Distance: d_ij = -ln |< Tr(Psi_i^+ Psi_j) >| / Tr(Psi^+ Psi).
Arm (a): orientation free.  Arm (b): orientation pinned (uniform on S^2, an intrinsic difference).
Standalone. Runtime: a few minutes.

RUN NOTE (2026-11-23, added after the run of record; code unchanged): VERDICT FAIL.
  Arm (a): the free orientation neither aligns (|mean n| ~ 0.09) nor persists (|<n_i>| median 0.02-0.04): it
  wanders -- so it is never a lasting difference; route 1's "syncs away" was an unmeasured claim and is corrected.
  Arm (b): pinned orientation makes -ln|overlap| NOT a metric (antiparallel clocks have zero overlap: 439 / 5822 / 72
  triangle violations beyond 5 sigma); correlation dimension 3.09 / 2.68 / 3.32 (the labels' 1 + 2) but MDS 33/23/43.
"""
import itertools
import math

import numpy as np

SEED = 20261123
W, N, NTWIN = 0.1, 120, 20
SETTINGS = [(0.03, 0.05), (0.06, 0.05), (0.03, 0.10)]
BURN, T, EVERY, NB = 20000, 400000, 4, 20
C0S = C3S = 0.5


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def run(omega, J, sigma, rng, pinned, n0):
    n_ = len(omega)
    al = rng.uniform(0, 2 * np.pi, n_)
    n = n0.copy() if pinned else unit(rng.standard_normal((n_, 3)))
    acc = np.zeros((NB, n_, n_), complex)
    nsum = np.zeros((n_, 3))
    align, rsync, cnt = 0.0, 0.0, 0
    per = T // NB
    for t in range(BURN + T):
        z = np.exp(1j * al)
        Z = np.sum(np.conj(z))
        Y = (np.conj(z)[:, None] * n).sum(axis=0)
        al = al + omega - (J / n_) * np.imag(z * (C0S * Z + C3S * (n @ Y))) + sigma * rng.standard_normal(n_)
        if not pinned:
            g = (J / n_) * C3S * np.real(z[:, None] * Y[None, :])
            g -= (g * n).sum(axis=1)[:, None] * n
            xi = sigma * rng.standard_normal((n_, 3))
            xi -= (xi * n).sum(axis=1)[:, None] * n
            n = unit(n + g + xi)
        if t >= BURN and (t - BURN) % EVERY == 0:
            b = min((t - BURN) // per, NB - 1)
            zc = np.conj(z)
            acc[b] += C0S * np.outer(zc, z) + C3S * ((zc[:, None] * n) @ (z[:, None] * n).T)
            nsum += n
            align += np.linalg.norm(n.mean(axis=0))
            rsync += abs(z.mean())
            cnt += 1
    acc /= (per / EVERY)
    Cm = np.abs(acc.mean(axis=0))
    Cs = np.abs(acc).std(axis=0, ddof=1) / math.sqrt(NB)
    return Cm, Cs, np.linalg.norm(nsum / cnt, axis=1), align / cnt, rsync / cnt


def analyse(Cm, Cs, twins):
    n_ = Cm.shape[0]
    np.fill_diagonal(Cm, 1.0)
    d = -np.log(np.clip(Cm, 1e-300, None))
    sd = Cs / np.clip(Cm, 1e-300, None)
    np.fill_diagonal(sd, 0.0)
    off = d[~np.eye(n_, dtype=bool)]
    nviol, worst = 0, -1e9
    for i, j, k in itertools.combinations(range(n_), 3):
        for a, b, c in ((i, j, k), (j, k, i), (k, i, j)):
            s = math.sqrt(sd[a, c] ** 2 + sd[a, b] ** 2 + sd[b, c] ** 2)
            zv = (d[a, c] - d[a, b] - d[b, c]) / s if s > 0 else 0.0
            worst = max(worst, zv)
            nviol += zv > 5
    tw, tn = 0.0, 0
    for a, b in twins:
        for k in range(n_):
            if k in (a, b):
                continue
            s = math.hypot(sd[a, k], sd[b, k])
            zv = abs(d[a, k] - d[b, k]) / s if s > 0 else 0.0
            tw = max(tw, zv)
            tn += zv > 5
    Jc = np.eye(n_) - np.ones((n_, n_)) / n_
    ev = np.sort(np.linalg.eigvalsh(-0.5 * Jc @ (d ** 2) @ Jc))[::-1]
    nsig = int(np.sum(ev > 0.05 * ev[0]))
    rs = np.sort(off)
    lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
    grid = np.linspace(lo, hi, 25)
    slope = np.polyfit(np.log(grid), np.log([np.sum(rs < r) for r in grid]), 1)[0]
    return dict(off=off, nviol=nviol, worst=worst, tn=tn, tw=tw, nsig=nsig, ev=ev, slope=slope, lo=lo, hi=hi)


def main():
    rng = np.random.default_rng(SEED)
    print("D3 route 2 -- the clock's orientation as a second difference.  Prereg: preregs/D3_route2_prereg.md\n")
    base = rng.uniform(-W / 2, W / 2, N - NTWIN)
    omega = np.concatenate([base, base[:NTWIN]])
    nb = unit(rng.standard_normal((N - NTWIN, 3)))
    n0 = np.concatenate([nb, nb[:NTWIN]])
    twins = [(a, N - NTWIN + a) for a in range(NTWIN)]
    res = {"a": [], "b": []}
    g1_persist = []
    for arm, pinned in (("a", False), ("b", True)):
        print("=" * 100)
        print(f"ARM ({arm}): orientation {'PINNED (an intrinsic difference, given)' if pinned else 'FREE (dynamical)'}")
        print("=" * 100)
        for J, sigma in SETTINGS:
            Cm, Cs, npers, align, rsync = run(omega, J, sigma, rng, pinned, n0)
            A = analyse(Cm, Cs, twins)
            res[arm].append(A)
            print(f"  J = {J}, sigma = {sigma}:  phase sync |mean e^(ia)| = {rsync:.3f}")
            if not pinned:
                frac = float(np.mean(npers > 0.5))
                persists = frac > 0.5 and align < 0.5
                g1_persist.append(persists)
                print(f"    G1 orientation: time-averaged |<n_i>| median {np.median(npers):.3f} (fraction > 0.5: {frac:.2f}); "
                      f"population alignment |mean n| = {align:.3f}  -> {'PERSISTS as a difference' if persists else 'does NOT persist as a difference'}")
            print(f"    distances: min {A['off'].min():.3f}  median {np.median(A['off']):.3f}  max {A['off'].max():.3f}")
            print(f"    G2 triangle: violations beyond 5 sigma {A['nviol']} (worst {A['worst']:+.1f})   "
                  f"G3 twins: beyond 5 sigma {A['tn']} (worst {A['tw']:.1f})")
            print(f"    G4 MDS eigenvalues above 5%: {A['nsig']} (top five " + ", ".join(f"{e:.3g}" for e in A['ev'][:5])
                  + f");  correlation dimension on [{A['lo']:.2f}, {A['hi']:.2f}]: {A['slope']:.2f}")
        print()
    three = lambda A: A["nsig"] == 3 and 2.7 <= A["slope"] <= 3.3
    a3 = all(three(A) for A in res["a"])
    b3 = all(three(A) for A in res["b"])
    g2 = all(A["nviol"] == 0 for arm in res.values() for A in arm)
    g3 = all(A["tn"] == 0 for arm in res.values() for A in arm)
    print("=" * 100)
    v = "PASS (three derived)" if a3 else ("TIED (three from the labels, inherited from the field form)" if b3 else "FAIL")
    print(f"VERDICT: {v}")
    print(f"  G1 orientation persists as a difference (arm a), per setting: {g1_persist}")
    print(f"  G2 metric (all runs): {g2}   G3 lemma (all runs): {g3}")
    print(f"  G4 three at all settings -- arm (a): {a3}   arm (b): {b3}")


if __name__ == "__main__":
    main()
