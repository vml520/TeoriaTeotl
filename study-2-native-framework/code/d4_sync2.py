#!/usr/bin/env python3
"""D4, route 2b -- gravity from syncing on clocks that hold their tick (the present form's clocks at f = 0.359), with contraction
and heat readouts; plus heat tracked in route 2's disc arena (route 2's code path and random streams, unchanged).

Pre-registration: ../preregs/D4_route2b_prereg.md (registered 2026-11-28, before this script).
Usage: python3 d4_sync2.py 2b10 | 2b025 | 2h10 | 2h05     (route 2b at J = 0.10 / 0.025 | heat in route 2's arena at J = 0.10 / 0.05)
Heat: kinetic temperature = variance of the per-tick advance about the clock's own mean; slow heat = variance of 100-tick window means.
Imports d3_frames4, d3_frames6 and d4_sync (unchanged). Runtime: 10-30 minutes per part.

RUN NOTE (2026-11-28, after the runs of record; code unchanged since the smoke test):
  Route 2b VERDICT FAIL, as predicted. J = 0.10: UNIFORM -- every clock shifts alike (sd 1.3e-7); the locked group's tick moves to the
    weighted mean of the natural ticks (+2.5e-3 with the faster cluster, -2.5e-3 with the slower). J = 0.025: PULL -- delta s tracks
    (cluster tick - own tick), r = +0.92 to +0.98; arm A near quarter +7.4e-4 (SE 1.1e-3), 43% negative.
  Contraction (readout): J = 0.10 uniform, all distances x 0.73; J = 0.025 near x 0.60-0.65, far x 0.87-0.90 (stronger near the
    concentration; "near" is partly the clocks that locked onto it).
  Heat (readout): J = 0.10 cold and even (T_slow ~3.5e-7, below the control's 4.8e-7). J = 0.025 near clocks and the cluster COLD
    (T_slow 1.6-1.9e-6), far clocks HOT (3.8-5.8e-5, above the control's 7.3e-6); kinetic T far 4.4-4.7e-4 vs near 4.04e-4.
  Heat in route 2's disc arena: reproduces route 2 exactly (all six near-quarter means); heat even across distance; its level follows the
    cluster's turning (kinetic T 1.87e-2 faster / 1.28e-2 slower vs 1.58e-2 control at J = 0.10). The disc kinetic T includes the
    coherent wobble of the body-frame rates, so the slow heat of the tick is the cleaner readout.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d3_frames4 as d4  # noqa: E402
import d3_frames6 as d6  # noqa: E402
import d4_sync as ds  # noqa: E402

NPOP, M, SIG, R, F_OWN = 120, 40, 0.02, 0.02, 0.359
BURN, T, WIN = 20000, 100000, 100
ARMS_2B = {"A (same as the mean)": 0.0, "B (faster)": 0.01, "C (slower)": -0.01}


class Heat:
    """Per-clock accumulators: mean and variance of a per-tick quantity, and the variance of its WIN-tick window means."""
    def __init__(self, n):
        self.s = np.zeros(n); self.q = np.zeros(n); self.c = 0
        self.w = np.zeros(n); self.wc = 0; self.ws = np.zeros(n); self.wq = np.zeros(n); self.nw = 0

    def add(self, x):
        self.s += x; self.q += x * x; self.c += 1; self.w += x; self.wc += 1
        if self.wc == WIN:
            m = self.w / WIN; self.ws += m; self.wq += m * m; self.nw += 1; self.w[:] = 0; self.wc = 0

    def mean(self):
        return self.s / self.c

    def T(self):
        return self.q / self.c - (self.s / self.c) ** 2

    def T_slow(self):
        return self.wq / self.nw - (self.ws / self.nw) ** 2


# ------------------------------------------------------------------------------------------------ route 2b: the present form's clocks
def run_2b(J, s_c, with_cluster):
    base = np.random.default_rng(5600)
    s = d4.demean(base.uniform(-R, R, NPOP)); wv = d4.demean(d4.ball(NPOP, 3, R, base))
    rp, rc = np.random.default_rng(5601), np.random.default_rng(5602)
    if with_cluster:
        s = np.r_[s, np.full(M, s_c)]; wv = np.vstack([wv, np.zeros((M, 3))])
    n = len(s); c0s, c3s = 1 - F_OWN, F_OWN
    a = np.zeros(n); nv = np.tile([0.0, 0.0, 1.0], (n, 1))
    tick, ndir = Heat(n), Heat(n); Oacc = np.zeros((n, n)); co = 0
    for t in range(BURN + T):
        a_prev, n_prev = a.copy(), nv.copy()
        a = a + 0.2 + s; nv = d4.unit(d4.rodrigues(nv, wv))
        z = np.exp(1j * a)
        Cm = np.real(np.outer(z, np.conj(z))); Sm = np.imag(np.outer(np.conj(z), z)); A = c0s + c3s * (nv @ nv.T)
        xa = np.empty(n); xa[:NPOP] = SIG * rp.standard_normal(NPOP)
        xn = np.empty((n, 3)); xn[:NPOP] = SIG * rp.standard_normal((NPOP, 3))
        if n > NPOP:
            xa[NPOP:] = SIG * rc.standard_normal(n - NPOP); xn[NPOP:] = SIG * rc.standard_normal((n - NPOP, 3))
        a = a + (J / NPOP) * np.sum(A * Sm, axis=1) + xa
        g = (J / NPOP) * c3s * (Cm @ nv); g -= (g * nv).sum(1)[:, None] * nv
        xn -= (xn * nv).sum(1)[:, None] * nv
        nv = d4.unit(nv + g + xn)
        if t >= BURN:
            tick.add(a - a_prev); ndir.add(0.5 * np.sum((nv - n_prev) ** 2, axis=1))
            if (t - BURN) % 20 == 0:
                z = np.exp(1j * a)
                Oacc += np.real(np.outer(z, np.conj(z))) * (c0s + c3s * (nv @ nv.T)); co += 1
    return tick, ndir, Oacc / co


def heat_line(label, idx, tick, ndir):
    return (f"{label}: T {tick.T()[idx].mean():.3e}, T_slow {tick.T_slow()[idx].mean():.3e}, "
            f"direction {ndir.mean()[idx].mean():.3e}")


def report_2b(J):
    print(f"D4 route 2b, J = {J}: the present form's clocks (f = {F_OWN}), which hold their tick.  Prereg: preregs/D4_route2b_prereg.md\n")
    t0, n0, O0 = run_2b(J, None, False)
    s0 = t0.mean(); P = np.arange(NPOP)
    d0pop = np.sqrt(np.clip(2 - 2 * O0, 0, None))
    print(f"control: mean tick {s0.mean():.6f} rad per tick (sd {s0.std():.2e}); mean overlap {O0.mean():.3f}")
    print("   heat, " + heat_line("population", P, t0, n0) + "\n")
    for name, sc in ARMS_2B.items():
        tk, nd, O = run_2b(J, sc, True)
        s = tk.mean(); dsv = s[:NPOP] - s0
        d = np.sqrt(np.clip(2 - 2 * O[:NPOP, NPOP:].mean(1), 0, None))
        order = np.argsort(d); q4 = NPOP // 4; near, far = order[:q4], order[-q4:]
        mn, se = dsv[near].mean(), dsv[near].std(ddof=1) / np.sqrt(q4)
        frac_neg = float(np.mean(dsv[near] < 0)); ratio = np.abs(dsv[near]).mean() / max(np.abs(dsv[far]).mean(), 1e-30)
        cl = s[NPOP:].mean()
        pull = float(np.corrcoef(dsv, cl - s0)[0, 1]) if dsv.std() > 1e-15 else float("nan")
        dpop = np.sqrt(np.clip(2 - 2 * O[:NPOP, :NPOP], 0, None))
        con = dpop.sum(1) / np.maximum(d0pop.sum(1), 1e-30)
        print(f"arm {name}: cluster tick {cl:.6f}; cluster-population mean overlap {O[:NPOP, NPOP:].mean():.3f}")
        print(f"   distance from the cluster: near quarter {d[near].mean():.4f}, far quarter {d[far].mean():.4f}")
        print(f"   delta s: population mean {dsv.mean():+.3e}, sd across clocks {dsv.std():.2e}")
        print(f"   near quarter: mean {mn:+.3e} (SE {se:.1e}), {100 * frac_neg:.0f}% negative; |near| / |far| = {ratio:.2f}")
        print(f"   correlation of delta s with (cluster tick - own tick): {pull:+.3f}; with distance: "
              f"{float(np.corrcoef(dsv, d)[0, 1]) if dsv.std() > 1e-15 else float('nan'):+.3f}")
        print(f"   contraction (distance to the rest of the population, with / without the cluster): near {con[near].mean():.4f}, "
              f"far {con[far].mean():.4f}, all {con.mean():.4f}")
        print("   heat, " + heat_line("near", near, tk, nd) + "; " + heat_line("far", far, tk, nd)
              + "; " + heat_line("cluster", np.arange(NPOP, NPOP + M), tk, nd))
        grav = name.startswith("A") and mn < -3 * se and frac_neg >= 0.8 and ratio >= 3
        print(f"   -> {'GRAVITY-LIKE' if grav else 'not gravity-like'}\n")


# ------------------------------------------------------------------------------------------------ heat in route 2's disc arena
def body_increment(q0, q1):
    dq = d4.qmul(ds.conj(q0), q1); dq = np.where(dq[:, :1] < 0, -dq, dq)
    v = dq[:, 1:]; vn = np.linalg.norm(v, axis=1); ang = 2 * np.arctan2(vn, dq[:, 0])
    return np.where(vn[:, None] > 1e-15, ang[:, None] * v / np.maximum(vn, 1e-15)[:, None], 0.0)


def run_2h(J, Lc, rng_pop, rng_clu, with_cluster):
    """d4_sync.run, operation for operation and draw for draw, plus heat accumulators (which draw nothing)."""
    rng0 = np.random.default_rng(4999)
    dL = d4.demean(d4.ball(ds.NPOP, 3, ds.R, rng0))
    L = dL + np.array([0.0, 0.0, 0.2])
    q = d4.unit(rng_pop.standard_normal((ds.NPOP, 4)))
    if with_cluster:
        L = np.vstack([L, np.tile([0.0, 0.0, Lc], (ds.M, 1))])
        qc = d4.unit(rng_clu.standard_normal(4)); q = np.vstack([q, np.tile(qc, (ds.M, 1))])
    n = len(q); W = np.ones((n, n))
    s_acc = np.zeros(n); c = 0; Oacc = np.zeros((n, n)); co = 0
    hk = [Heat(n), Heat(n), Heat(n)]
    for t in range(ds.BURN + ds.T):
        nz = d4.body_z(q)
        q_free = d4.unit(d4.qmul(d4.rotq(L - 0.5 * (L * nz).sum(1)[:, None] * nz), q))
        F = (J / ds.NPOP) * d6.gradA(q_free, W); F -= (F * q_free).sum(1)[:, None] * q_free
        xi = np.empty((n, 4)); xi[:ds.NPOP] = ds.SIG * rng_pop.standard_normal((ds.NPOP, 4))
        if n > ds.NPOP:
            xi[ds.NPOP:] = ds.SIG * rng_clu.standard_normal((n - ds.NPOP, 4))
        xi -= (xi * q_free).sum(1)[:, None] * q_free
        q_new = d4.unit(q_free + F + xi)
        if t >= ds.BURN:
            s_acc += ds.spin_increment(q, q_new); c += 1
            bw = body_increment(q, q_new)
            for k in range(3):
                hk[k].add(bw[:, k])
            if (t - ds.BURN) % 20 == 0:
                Oacc += d6.overlapA(q_new); co += 1
        q = q_new
    return s_acc / c, Oacc / co, hk


def disc_T(hk, idx):
    I = (1.0, 1.0, 2.0)
    return float(np.mean(sum(I[k] * hk[k].T()[idx] for k in range(3)) / 3)), float(np.mean(hk[2].T_slow()[idx]))


def report_2h(J):
    print(f"Heat in route 2's disc arena, J = {J} (route 2's code path and random streams).  Prereg: preregs/D4_route2b_prereg.md\n")
    printed = {0.10: {"A": 6.770e-05, "B": 7.973e-05, "C": -3.330e-04}, 0.05: {"A": 2.947e-05, "B": -1.664e-04, "C": 1.532e-03}}[J]
    s0, O0, h0 = run_2h(J, None, np.random.default_rng(5101), np.random.default_rng(5102), False)
    P = np.arange(ds.NPOP); T0, Ts0 = disc_T(h0, P)
    print(f"control: disc kinetic temperature {T0:.3e}; slow heat of the tick {Ts0:.3e}\n")
    for name, Lc in ds.ARMS.items():
        s, O, hk = run_2h(J, Lc, np.random.default_rng(5101), np.random.default_rng(5102), True)
        dsv = s[:ds.NPOP] - s0
        d = np.sqrt(np.clip(2 - 2 * O[:ds.NPOP, ds.NPOP:].mean(1), 0, None))
        order = np.argsort(d); q4 = ds.NPOP // 4; near, far = order[:q4], order[-q4:]
        mn = dsv[near].mean(); key = name[0]
        same = f"{mn:+.3e}" == f"{printed[key]:+.3e}"
        Tn, Tsn = disc_T(hk, near); Tf, Tsf = disc_T(hk, far); Tc, Tsc = disc_T(hk, np.arange(ds.NPOP, ds.NPOP + ds.M))
        print(f"arm {name}: reproduces route 2 (near-quarter mean delta s {mn:+.3e} vs printed {printed[key]:+.3e}): {'yes' if same else 'NO'}")
        print(f"   disc kinetic temperature: near {Tn:.3e}, far {Tf:.3e}, cluster {Tc:.3e}; slow heat of the tick: near {Tsn:.3e}, "
              f"far {Tsf:.3e}, cluster {Tsc:.3e}\n")


if __name__ == "__main__":
    arg = sys.argv[1]
    {"2b10": lambda: report_2b(0.10), "2b025": lambda: report_2b(0.025), "2h10": lambda: report_2h(0.10), "2h05": lambda: report_2h(0.05)}[arg]()
