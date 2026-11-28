#!/usr/bin/env python3
"""D4 route 4 (contraction toward a concentration, selection controlled) and the heat test (cold inside, hot outside?), on one set of runs.

Pre-registrations: ../preregs/D4_route4_prereg.md and ../preregs/heat_prereg.md (registered 2026-11-28, before this script).
Usage: python3 d4_contraction_heat.py 015 | 025 | 04 | 10 | summary     (J = 0.015 / 0.025 / 0.04 / 0.10; summary reads their results)
The present form's clocks at f = 0.359 (route 2b's arena and population draws). Grouping by NATURAL-RATE distance from the concentration,
r_i = sqrt((s_i - s_c)^2 + |w_i|^2), fixed before the run. Imports d3_frames4 and d4_sync2 (unchanged). Runtime: 15-30 minutes per part.

RUN NOTE (2026-11-28, after the runs of record; code unchanged since the smoke test):
  ROUTE 4: PARTIAL. kappa < 1 for 100% (J = 0.025) and 96% (J = 0.04) -- contraction toward the concentration is universal. Graded with
    distance at J = 0.025 (rho +0.631; quarters 0.406, 0.535, 0.561, 0.735), nearly even at J = 0.04 (rho +0.267 < 0.5; 0.558, 0.665,
    0.676, 0.671), where the population is already largely in step (control overlap 0.585).
  HEAT TEST: NOT GENERAL. H1 (the concentration is cold) holds in 12/12. H2 fails where the hold is weak (J = 0.015 all M; J = 0.025 M = 20:
    near clocks heated too); H3 fails where the hold is strong (J = 0.025 M = 80; J = 0.04 all M; and J = 0.10, outside the verdict: far
    clocks cooled too). All three hold only at J = 0.025, M = 40 (near x0.25, far x6.4). Post hoc reading, not registered: heat sits
    wherever clocks slip against the concentration, and the boundary of what it holds moves outward as the hold strengthens. Where heat
    sits: HOT FAR in the clearest case (rising to the farthest tenth); "EDGE-PEAKED" at J = 0.04 only in a ratio profile where every
    tenth is cooled (0.16-0.78 of the control).
"""
import json
import os
import sys

import numpy as np
from scipy.stats import spearmanr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d3_frames4 as d4  # noqa: E402
import d4_sync2 as s2  # noqa: E402

NPOP, SIG, R, F_OWN = 120, 0.02, 0.02, 0.359
BURN, T = 20000, 100000
MS = (20, 40, 80)
HERE = os.path.dirname(os.path.abspath(__file__))


def population():
    base = np.random.default_rng(5600)                                      # route 2b's draws
    return d4.demean(base.uniform(-R, R, NPOP)), d4.demean(d4.ball(NPOP, 3, R, base))


def run(J, M):
    s, wv = population()
    rp, rc = np.random.default_rng(5601), np.random.default_rng(5602)
    if M:
        s = np.r_[s, np.zeros(M)]; wv = np.vstack([wv, np.zeros((M, 3))])
    n = len(s); c0s, c3s = 1 - F_OWN, F_OWN
    a = np.zeros(n); nv = np.tile([0.0, 0.0, 1.0], (n, 1))
    tick = s2.Heat(n); Oacc = np.zeros((n, n)); co = 0
    for t in range(BURN + T):
        a_prev = a.copy()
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
            tick.add(a - a_prev)
            if (t - BURN) % 20 == 0:
                z = np.exp(1j * a)
                Oacc += np.real(np.outer(z, np.conj(z))) * (c0s + c3s * (nv @ nv.T)); co += 1
    return tick, Oacc / co


def dist(Obar):
    return np.sqrt(np.clip(2 - 2 * Obar, 0, None))


def main(key):
    J = {"015": 0.015, "025": 0.025, "04": 0.04, "10": 0.10}[key]
    s, wv = population(); r = np.sqrt(s ** 2 + np.sum(wv ** 2, axis=1))
    order = np.argsort(r); q4 = NPOP // 4; near, far = order[:q4], order[-q4:]
    place = order[:12]; tenths = np.array_split(order, 10)
    print(f"J = {J}.  Preregs: preregs/D4_route4_prereg.md, preregs/heat_prereg.md\n")
    t0, O0 = run(J, 0)
    partly = bool(O0.mean() < 0.9)
    Ts0 = t0.T_slow(); T0 = t0.T()
    print(f"control: mean overlap {O0.mean():.3f} ({'partly locked' if partly else 'fully locked'}); population T_slow {Ts0.mean():.3e}, "
          f"T {T0.mean():.3e}\n")
    out = {"J": J, "partly": partly, "configs": {}}
    Op = O0[:NPOP, :NPOP].copy()
    d0 = np.empty(NPOP)
    for i in range(NPOP):
        ref = [j for j in place if j != i]
        d0[i] = dist(Op[i, ref].mean())
    for M in MS:
        tk, O = run(J, M)
        Ts = tk.T_slow(); Tk = tk.T()
        h1 = bool(Ts[NPOP:].mean() < Ts0.mean())
        h2 = bool(Ts[near].mean() < Ts0[near].mean())
        h3 = bool(Ts[far].mean() > Ts0[far].mean())
        prof = [float(Ts[g].mean() / max(Ts0[g].mean(), 1e-30)) for g in tenths]
        hot = int(np.argmax(prof)); edge = hot != 9 and prof[hot] >= 1.5 * prof[9]
        print(f"M = {M}: concentration-population mean overlap {O[:NPOP, NPOP:].mean():.3f}")
        print(f"   heat: concentration T_slow {Ts[NPOP:].mean():.3e} vs control population {Ts0.mean():.3e} (H1 {'holds' if h1 else 'FAILS'}); "
              f"near {Ts[near].mean():.3e} vs {Ts0[near].mean():.3e} (H2 {'holds' if h2 else 'FAILS'}); "
              f"far {Ts[far].mean():.3e} vs {Ts0[far].mean():.3e} (H3 {'holds' if h3 else 'FAILS'})")
        print(f"   heat by tenths of natural-rate distance (with / control): " + ", ".join(f"{x:.2f}" for x in prof)
              + f" -> {'EDGE-PEAKED' if edge else 'HOT FAR'} (hottest tenth {hot + 1})")
        print(f"   kinetic T: concentration {Tk[NPOP:].mean():.3e}, near {Tk[near].mean():.3e}, far {Tk[far].mean():.3e} "
              f"(control near {T0[near].mean():.3e}, far {T0[far].mean():.3e})")
        cfg = {"h1": h1, "h2": h2, "h3": h3, "edge": bool(edge), "profile": prof}
        if M == 40 and J in (0.025, 0.04):
            d = dist(O[:NPOP, NPOP:].mean(1)); kap = d / np.maximum(d0, 1e-30)
            frac = float(np.mean(kap < 1)); rho = float(spearmanr(kap, r).correlation)
            dpop0 = dist(O0[:NPOP, :NPOP]); dpop = dist(O[:NPOP, :NPOP])
            con = dpop.sum(1) / np.maximum(dpop0.sum(1), 1e-30)
            qs = np.array_split(order, 4)
            print(f"   ROUTE 4: kappa < 1 for {100 * frac:.0f}% of clocks; Spearman rho(kappa, r) = {rho:+.3f}; kappa by quarters of r: "
                  + ", ".join(f"{kap[g].mean():.3f}" for g in qs)
                  + "; distance to the rest by quarters: " + ", ".join(f"{con[g].mean():.3f}" for g in qs))
            cfg.update({"kappa_frac": frac, "rho": rho})
        out["configs"][str(M)] = cfg
        print()
    with open(os.path.join(HERE, f"d4_contraction_heat_{key}.json"), "w") as fh:
        json.dump(out, fh, indent=1)


def summary():
    res = {}
    for key in ("015", "025", "04", "10"):
        with open(os.path.join(HERE, f"d4_contraction_heat_{key}.json")) as fh:
            res[key] = json.load(fh)
    print("SUMMARY\n")
    r4 = [res[k]["configs"]["40"] for k in ("025", "04")]
    ok4 = [c["kappa_frac"] >= 0.8 and c["rho"] >= 0.5 for c in r4]
    v4 = "CONTRACTION TOWARD THE CONCENTRATION" if all(ok4) else "PARTIAL" if any(ok4) else "FAIL"
    print(f"ROUTE 4: J = 0.025: kappa<1 {100 * r4[0]['kappa_frac']:.0f}%, rho {r4[0]['rho']:+.3f}; J = 0.04: kappa<1 "
          f"{100 * r4[1]['kappa_frac']:.0f}%, rho {r4[1]['rho']:+.3f} -> {v4}\n")
    fails = []
    for key, rr in res.items():
        for M, c in rr["configs"].items():
            tag = f"J {rr['J']}, M {M}{'' if rr['partly'] else ' (fully locked: reported, not in the verdict)'}"
            st = ", ".join(f"{h} {'holds' if c[h.lower()] else 'FAILS'}" for h in ("H1", "H2", "H3"))
            print(f"   {tag}: {st}; {'EDGE-PEAKED' if c['edge'] else 'HOT FAR'}")
            if rr["partly"]:
                fails += [f"{h} at J {rr['J']}, M {M}" for h in ("H1", "H2", "H3") if not c[h.lower()]]
    print(f"\nHEAT TEST: {'GENERAL' if not fails else 'NOT GENERAL -- fails: ' + '; '.join(fails)}")


if __name__ == "__main__":
    summary() if sys.argv[1] == "summary" else main(sys.argv[1])
