#!/usr/bin/env python3
"""D4, route 2 -- gravity from syncing: does a concentration of turning make the clocks near it (in the syncing distance) tick slower?

Pre-registration: ../preregs/D4_route2_prereg.md (registered 2026-11-26, before this script).
Arena: route 35a's (native rigid-body discs, I = 1:1:2; A3A's own overlap O_A; fixed attractive links J / N_pop), plus a cluster of
M = 40 identical clocks. The tick is the spin, measured as the body-frame z component of the per-tick rotation.
Usage: python3 d4_sync.py 10 | 05      (J = 0.10 or 0.05)
Imports d3_frames4 and d3_frames6 (unchanged). Runtime: 15-30 minutes per part.

RUN NOTE (2026-11-28, after the runs of record; code unchanged since the smoke test):
  VERDICT FAIL at J = 0.10 and 0.05, every arm: not gravity-like.
  PULL: delta s tracks (cluster tick - own tick), correlation +0.76 to +0.85 in all six cases; NO distance dependence (correlation with
    distance -0.10 to +0.08; |near| / |far| = 0.98-1.26). Arm A at J = 0.1: near quarter +6.8e-5 (faster), 27% negative.
  ⚠ CAVEAT: the clocks barely tick on average -- population mean spin -3e-5 / +1.3e-4 rad per tick against 1/2 |L| = 0.1 for aligned
    axes. Under jitter the disc's axis wanders relative to its angular momentum (route 34), so 1/2 L.n averages toward zero; the
    "faster" / "slower" clusters did not tick faster / slower (cluster ticks 3e-5 to 2e-3).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d3_frames4 as d4  # noqa: E402
import d3_frames6 as d6  # noqa: E402

NPOP, M, SIG, R = 120, 40, 0.02, 0.05
BURN, T = 20000, 100000
ARMS = {"A (same as the mean)": 0.2, "B (faster)": 0.3, "C (slower)": 0.1}


def conj(q):
    return q * np.array([1.0, -1.0, -1.0, -1.0])


def spin_increment(q0, q1):
    dq = d4.qmul(conj(q0), q1)
    dq = np.where(dq[:, :1] < 0, -dq, dq)                                   # q and -q are the same frame
    v = dq[:, 1:]; vn = np.linalg.norm(v, axis=1)
    ang = 2 * np.arctan2(vn, dq[:, 0])
    return np.where(vn > 1e-15, ang * v[:, 2] / np.maximum(vn, 1e-15), 0.0)  # body-frame z component


def run(J, Lc, rng_pop, rng_clu, with_cluster):
    rng0 = np.random.default_rng(4999)
    dL = d4.demean(d4.ball(NPOP, 3, R, rng0))
    L = dL + np.array([0.0, 0.0, 0.2])
    q = d4.unit(rng_pop.standard_normal((NPOP, 4)))
    if with_cluster:
        L = np.vstack([L, np.tile([0.0, 0.0, Lc], (M, 1))])
        qc = d4.unit(rng_clu.standard_normal(4)); q = np.vstack([q, np.tile(qc, (M, 1))])
    n = len(q); W = np.ones((n, n))
    s_acc = np.zeros(n); c = 0; Oacc = np.zeros((n, n)); co = 0
    for t in range(BURN + T):
        nz = d4.body_z(q)
        q_free = d4.unit(d4.qmul(d4.rotq(L - 0.5 * (L * nz).sum(1)[:, None] * nz), q))
        F = (J / NPOP) * d6.gradA(q_free, W); F -= (F * q_free).sum(1)[:, None] * q_free
        xi = np.empty((n, 4)); xi[:NPOP] = SIG * rng_pop.standard_normal((NPOP, 4))
        if n > NPOP:
            xi[NPOP:] = SIG * rng_clu.standard_normal((n - NPOP, 4))
        xi -= (xi * q_free).sum(1)[:, None] * q_free
        q_new = d4.unit(q_free + F + xi)
        if t >= BURN:
            s_acc += spin_increment(q, q_new); c += 1
            if (t - BURN) % 20 == 0:
                Oacc += d6.overlapA(q_new); co += 1
        q = q_new
    return s_acc / c, Oacc / co


def main(J):
    print(f"D4 route 2, J = {J}.  Prereg: preregs/D4_route2_prereg.md\n")
    s0, O0 = run(J, None, np.random.default_rng(5101), np.random.default_rng(5102), False)
    print(f"control (no cluster): population mean tick {s0.mean():.6f} rad per tick, spread (sd) {s0.std():.2e}; "
          f"mean overlap {O0.mean():.3f}\n")
    for name, Lc in ARMS.items():
        s, O = run(J, Lc, np.random.default_rng(5101), np.random.default_rng(5102), True)
        ds = s[:NPOP] - s0
        d = np.sqrt(np.clip(2 - 2 * O[:NPOP, NPOP:].mean(1), 0, None))
        order = np.argsort(d); q4 = NPOP // 4
        near, far = order[:q4], order[-q4:]
        mn, se = ds[near].mean(), ds[near].std(ddof=1) / np.sqrt(q4)
        frac_neg = float(np.mean(ds[near] < 0))
        ratio = np.abs(ds[near]).mean() / max(np.abs(ds[far]).mean(), 1e-30)
        cl_rate = s[NPOP:].mean()
        pull = float(np.corrcoef(ds, cl_rate - s0)[0, 1]) if ds.std() > 0 else float("nan")
        spread = ds.std()
        print(f"arm {name}: cluster tick {cl_rate:.6f}; cluster-population mean overlap {O[:NPOP, NPOP:].mean():.3f}")
        print(f"   distance from the cluster: near quarter {d[near].mean():.4f}, far quarter {d[far].mean():.4f}")
        print(f"   change in tick, delta s: population mean {ds.mean():+.3e}, sd across clocks {spread:.2e}")
        print(f"   near quarter: mean {mn:+.3e} (SE {se:.1e}), {100 * frac_neg:.0f}% negative; |near| / |far| = {ratio:.2f}")
        print(f"   correlation of delta s with (cluster tick - own tick): {pull:+.3f}; with distance: "
              f"{float(np.corrcoef(ds, d)[0, 1]):+.3f}")
        grav = (name.startswith("A") and mn < -3 * se and frac_neg >= 0.8 and ratio >= 3)
        print(f"   -> {'GRAVITY-LIKE' if grav else 'not gravity-like'}\n")


if __name__ == "__main__":
    main({"10": 0.10, "05": 0.05}[sys.argv[1]])
