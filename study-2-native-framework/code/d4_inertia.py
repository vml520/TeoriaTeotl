#!/usr/bin/env python3
"""D4, route 9 -- temporal inertia: each clock carries its own turning L and ticks at L / I, with I = 1 + kappa * rho, rho = the density of
turning it is in step with; syncing is a torque that passes turning between clocks, conserving the total. Does a concentration slow the
clocks near it?

Pre-registration: ../preregs/D4_route9_prereg.md (registered 2026-11-28, before this script).
Usage: python3 d4_inertia.py 2e-5 | 2e-4 | 2e-3     (the torque strength J; each part runs kappa = 0, 0.5, 2.0)
Grouping by natural-rate distance from the concentration (fixed before the run). Imports d3_frames4 and d4_sync2 (unchanged).
Runtime: 10-20 minutes per part.

RUN NOTE (2026-11-28, after the runs of record; code unchanged since the smoke test): VERDICT FAIL -- no GRAVITY-LIKE profile at any (J, kappa).
  Classes: kappa = 0 NONE / PULL / NONE; kappa = 0.5 other / PULL / UNIFORM; kappa = 2 PULL / PULL / PULL (J = 2e-5 / 2e-4 / 2e-3).
  BUT with kappa > 0 the concentration SLOWS the clocks UNIVERSALLY: population mean delta s -1.3e-2 to -3.5e-2 (ticks ~0.17 -> ~0.14 at
  kappa = 0.5; ~0.08 -> ~0.07 at kappa = 2), 97-100% of the near quarter negative -- but EVEN, |near| / |far| = 0.97-1.22, because the
  concentration raises everyone's density in step alike (e.g. 0.81 near, 0.79 far vs 0.33 in the control): the all-to-all arena has no
  locality. kappa = 0 shows no such slowing. Form: rate per unit turning follows the skater's 1/(1 + kappa rho) (RMS 8e-5 to 2e-2), not
  compounding exp(-kappa rho) (5e-2 to 2.2e-1). Post hoc, not counted: as a cell factor 1/(1 + U) gives beta = 3/2, Mercury ~36".
  Heat: weak J -- the concentration heats everyone ~10x (T_slow 1.4-2.2e-4 vs 1.5-6.9e-5); strong J -- even.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d3_frames4 as d4  # noqa: E402
import d4_sync2 as s2  # noqa: E402

NPOP, M, R, SIG = 120, 40, 0.02, 0.005
BURN, T = 20000, 100000
KAPPAS = (0.0, 0.5, 2.0)


def population():
    return d4.demean(np.random.default_rng(5700).uniform(-R, R, NPOP))


def run(J, kappa, with_cluster):
    s = population(); L = 0.2 + s
    rp, rc = np.random.default_rng(5701), np.random.default_rng(5702)
    if with_cluster:
        L = np.r_[L, np.full(M, 0.2)]
    n = len(L); th = np.zeros(n)
    tick = s2.Heat(n); Oacc = np.zeros((n, n)); co = 0; rho_acc = np.zeros(n); L_acc = np.zeros(n)
    for t in range(BURN + T):
        D = th[None, :] - th[:, None]                                      # D[i, j] = th_j - th_i
        rho = (np.maximum(np.cos(D), 0).sum(1) - 1.0) / NPOP                # exclude j = i (cos 0 = 1)
        I = 1.0 + kappa * rho
        L = L + (J / NPOP) * np.sin(D).sum(1)                              # antisymmetric torques: total turning conserved
        xi = np.empty(n); xi[:NPOP] = SIG * rp.standard_normal(NPOP)
        if n > NPOP:
            xi[NPOP:] = SIG * rc.standard_normal(n - NPOP)
        step = L / I + xi
        th = th + step
        if t >= BURN:
            tick.add(step); rho_acc += rho; L_acc += L
            if (t - BURN) % 20 == 0:
                Oacc += np.cos(th[:, None] - th[None, :]); co += 1
    return tick, Oacc / co, rho_acc / T, L_acc / T


def main(Jkey):
    J = float(Jkey)
    s = population(); r_nat = np.abs(s)
    order = np.argsort(r_nat); q4 = NPOP // 4; near, far = order[:q4], order[-q4:]
    print(f"D4 route 9, J = {J}.  Prereg: preregs/D4_route9_prereg.md\n")
    for kappa in KAPPAS:
        t0, O0, rho0, L0 = run(J, kappa, False)
        tk, O, rho, Lm = run(J, kappa, True)
        s0, s1 = t0.mean(), tk.mean()
        ds = s1[:NPOP] - s0
        mn, se = ds[near].mean(), ds[near].std(ddof=1) / np.sqrt(q4)
        fneg = float(np.mean(ds[near] < 0)); ratio = np.abs(ds[near]).mean() / max(np.abs(ds[far]).mean(), 1e-30)
        cl = s1[NPOP:].mean()
        pull = float(np.corrcoef(ds, cl - s0)[0, 1]) if ds.std() > 1e-15 else float("nan")
        dsync = np.sqrt(np.clip(2 - 2 * O[:NPOP, NPOP:].mean(1), 0, None))
        print(f"kappa = {kappa}: control mean overlap {O0.mean():.3f}, mean tick {s0.mean():.6f}; with the concentration: its tick {cl:.6f}, "
              f"concentration-population overlap {O[:NPOP, NPOP:].mean():.3f}")
        print(f"   delta s: population mean {ds.mean():+.3e}, sd {ds.std():.2e}; near quarter {mn:+.3e} (SE {se:.1e}), {100 * fneg:.0f}% negative; "
              f"|near| / |far| = {ratio:.2f}; correlation with (concentration tick - own tick) {pull:+.3f}")
        print(f"   syncing distance from the concentration: near {dsync[near].mean():.3f}, far {dsync[far].mean():.3f}; mean density in step: "
              f"near {rho[near].mean():.3f}, far {rho[far].mean():.3f} (control {rho0[near].mean():.3f}, {rho0[far].mean():.3f})")
        Ts = tk.T_slow(); Ts0 = t0.T_slow()
        print(f"   heat T_slow: near {Ts[near].mean():.2e} (control {Ts0[near].mean():.2e}), far {Ts[far].mean():.2e} (control "
              f"{Ts0[far].mean():.2e}), concentration {Ts[NPOP:].mean():.2e}")
        if kappa > 0:
            q = s1 / Lm; skater = 1 / (1 + kappa * rho); comp = np.exp(-kappa * rho)
            print(f"   form of the slowing: RMS residual of rate-per-turning against 1/(1 + kappa rho) {np.sqrt(np.mean((q - skater) ** 2)):.2e}, "
                  f"against exp(-kappa rho) {np.sqrt(np.mean((q - comp) ** 2)):.2e}")
        grav = kappa > 0 and mn < -3 * se and fneg >= 0.8 and ratio >= 3
        cls = ("GRAVITY-LIKE" if grav else
               "UNIFORM" if ds.std() < 0.05 * max(abs(ds.mean()), 1e-30) else
               "PULL" if (np.isfinite(pull) and pull > 0.5) else
               "NONE" if abs(mn) < 3 * se else "other")
        print(f"   -> {cls}\n")


if __name__ == "__main__":
    main(sys.argv[1])
