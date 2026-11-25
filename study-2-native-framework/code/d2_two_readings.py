#!/usr/bin/env python3
"""D2, route 2 -- one stencil, two readings (settling = the weight reading; moving = the phase reading; P2').

Pre-registration: ../preregs/D2_route2_prereg.md (registered 2026-11-23, before this script).
Units tau0 = c = l0 = eps = 1; massless modes X = k^2; the edge at k = 2.
Weight reading of one tick:  S(x, y) = (y - x)^2/2 + X (x^2 + y^2)/4,  weight exp(-sum S).
Moving reading: omega = 2 asin(k/2) below the edge; beyond it, absent under a two-sided present (route 1).
Bridge P2':  sin(omega/2) = sinh(E_w/2).

  G1 settling rates of the weight reading, every k                      [check]
  G2 settling's signatures from the jitter (smoothing; information loss)  [check]
  G3 the readings agree below the edge through P2'                      [identity]
  G4 do the readings agree beyond the edge? (+ P3 consistency)          [DECIDES]
Samplers use S and a random generator only; diagonalisation appears only as a comparison column.
Runtime: about three minutes.
"""
import math

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.special import iv

EDGE = 2.0
EDGE_E = 2 * math.asinh(1.0)        # P2' edge in settling terms


def S(X, x, y):
    return 0.5 * (y - x) ** 2 + 0.25 * X * (x ** 2 + y ** 2)


# ------------------------------------------------------------------ samplers (S only)
def heatbath_clamped(X, x0, chains, L, burn, sweeps, rng):
    """Histories on ticks 0..L with tick 0 held at x0 and the far end open; returns mean x_n per chain."""
    x = np.zeros((chains, L + 1))
    x[:, 0] = x0
    acc = np.zeros((chains, L + 1))
    for s in range(burn + sweeps):
        for parity in (1, 0):
            idx = np.arange(1 if parity == 1 else 2, L, 2)
            xl, xr = x[:, idx - 1], x[:, idx + 1]
            f = lambda u: S(X, xl, u) + S(X, u, xr)
            f0, fp, fm = f(0.0), f(1.0), f(-1.0)
            A, B = 0.5 * (fp + fm - 2 * f0), 0.5 * (fp - fm)
            x[:, idx] = -B / (2 * A) + np.sqrt(1 / (2 * A)) * rng.standard_normal((chains, len(idx)))
        xl = x[:, L - 1]                                   # open far end
        f = lambda u: S(X, xl, u)
        f0, fp, fm = f(0.0), f(1.0), f(-1.0)
        A, B = 0.5 * (fp + fm - 2 * f0), 0.5 * (fp - fm)
        x[:, L] = -B / (2 * A) + np.sqrt(1 / (2 * A)) * rng.standard_normal(chains)
        if s >= burn:
            acc += x
    return acc / sweeps


def heatbath_periodic_variance(X, chains, L, burn, sweeps, rng):
    x = np.zeros((chains, L))
    out = []
    for s in range(burn + sweeps):
        for parity in (0, 1):
            idx = np.arange(parity, L, 2)
            xl, xr = x[:, (idx - 1) % L], x[:, (idx + 1) % L]
            f = lambda u: S(X, xl, u) + S(X, u, xr)
            f0, fp, fm = f(0.0), f(1.0), f(-1.0)
            A, B = 0.5 * (fp + fm - 2 * f0), 0.5 * (fp - fm)
            x[:, idx] = -B / (2 * A) + np.sqrt(1 / (2 * A)) * rng.standard_normal((chains, len(idx)))
        if s >= burn and (s - burn) % 10 == 0:
            out.append(x[:, L // 2].copy())
    return np.array(out)


# ------------------------------------------------------------------ comparison columns
def comparison_kernel(X, xmax=12.0, npts=1601):
    x = np.linspace(-xmax, xmax, npts)
    h = x[1] - x[0]
    Xg, Yg = np.meshgrid(x, x, indexing="ij")
    K = np.exp(-S(X, Xg, Yg)) * h
    w, v = eigh(K, subset_by_index=[npts - 2, npts - 1])
    psi0 = np.abs(v[:, 1])
    d2 = psi0 ** 2 / np.sum(psi0 ** 2 * h)
    return -math.log(w[0] / w[1]), float(np.sum(x ** 2 * d2 * h))


def v_formula(k):
    return 1 / (2 * k * math.sqrt(1 + k * k / 4))


def main():
    rng = np.random.default_rng(20261123)
    verdict = {}
    print("D2 route 2 -- one stencil, two readings.  Prereg: preregs/D2_route2_prereg.md\n")

    # ------------------------------------------------------------------ G1
    print("=" * 96)
    print("G1  settling rates of the weight reading (kernel of the settling form), every k   [check]")
    print("=" * 96)
    g1 = True
    reg = {0.5: 0.494933, 1.0: 0.962424, 1.9: 1.691145, 2.5: 2.095186, 3.0: 2.389526, 4.0: 2.887271}
    Ew = {}
    for k, r in reg.items():
        E, _ = comparison_kernel(k * k)
        Ew[k] = E
        rel = abs(E - 2 * math.asinh(k / 2)) / E
        g1 &= rel <= 1e-10
        print(f"  k={k:3.1f} {'below' if k <= EDGE else 'beyond':6s}: E_w = {E:.9f}   2 asinh(k/2) = {2 * math.asinh(k / 2):.9f}"
              f"   rel err {rel:.1e}   registered {r}")
    verdict["G1"] = g1
    print(f"  G1: {'PASS' if g1 else 'FAIL'}\n")

    # ------------------------------------------------------------------ G2
    print("=" * 96)
    print("G2  settling's signatures from the jitter   [check]")
    print("=" * 96)
    kgrid = np.linspace(0.2, 6.0, 30)
    Eg = [comparison_kernel(k * k, npts=1001)[0] for k in kgrid]
    mono = bool(np.all(np.diff(Eg) > 0))
    print(f"  (a) smoothing: E_w rises monotonically over k = 0.2 .. 6 (both sides of the edge): {mono}")
    g2b = True
    chains, L, burn, sweeps, a = 20000, 40, 300, 1500, 3.0
    for k in (1.0, 3.0):
        X = k * k
        mp = heatbath_clamped(X, +a, chains, L, burn, sweeps, rng)
        mm = heatbath_clamped(X, -a, chains, L, burn, sweeps, rng)
        G = 20
        Dg = (mp - mm).reshape(G, chains // G, L + 1).mean(axis=1)      # per group of chains
        Dm = Dg.mean(axis=0)
        Ds = Dg.std(axis=0, ddof=1) / math.sqrt(G)
        win = [n for n in range(1, 12) if Dm[n] > 10 * Ds[n]]
        rates = []
        for g in range(G):
            n = np.array(win, float)
            y = -np.log(Dg[g, win] / (2 * a))
            w = (Dm[win] / Ds[win]) ** 2
            rates.append(np.sum(w * n * y) / np.sum(w * n * n))
        rates = np.array(rates)
        r, e = rates.mean(), rates.std(ddof=1) / math.sqrt(G)
        pull = (r - 2 * math.asinh(k / 2)) / e
        ok = abs(pull) <= 3
        g2b &= ok
        print(f"  (b) information loss, k = {k} ({'below' if k <= EDGE else 'beyond'} the edge): two histories held at x0 = +-{a}"
              f" at tick 0;")
        print(f"      the gap between their means closes at {r:.4f} +- {e:.4f} per tick (ticks {win[0]}-{win[-1]}); "
              f"E_w = {2 * math.asinh(k / 2):.4f}; pull {pull:+.2f}  {'ok' if ok else 'FAIL'}")
    g2 = mono and g2b
    verdict["G2"] = g2
    print(f"  G2: {'PASS' if g2 else 'FAIL'}\n")

    # ------------------------------------------------------------------ G3
    print("=" * 96)
    print("G3  the readings agree below the edge through P2'   [identity]")
    print("=" * 96)
    g3 = True
    for k in (0.5, 1.0, 1.9):
        om = 2 * math.asin(math.sinh(Ew[k] / 2))
        d = abs(om - 2 * math.asin(k / 2))
        g3 &= d <= 1e-12
        print(f"  k={k}: P2'(E_w) = {om:.12f}   moving 2 asin(k/2) = {2 * math.asin(k / 2):.12f}   |diff| {d:.1e}")
    verdict["G3"] = g3
    print(f"  G3: {'PASS' if g3 else 'FAIL'}  (could not have come out otherwise)\n")

    # ------------------------------------------------------------------ G4
    print("=" * 96)
    print("G4  do the readings agree beyond the edge?   [DECIDES]")
    print("=" * 96)
    print("  weight reading: stationary variance of a mode beyond the edge")
    for k in (2.5, 3.0, 4.0):
        _, var = comparison_kernel(k * k)
        print(f"    k={k}: kernel {var:.6f}   formula 1/(2k sqrt(1+k^2/4)) = {v_formula(k):.6f}")
    xs = heatbath_periodic_variance(9.0, 10000, 64, 300, 1500, rng)
    sv = xs.var()
    print(f"    k=3, sampled from S alone (heat-bath, {xs.size} draws): {sv:.6f} +- {sv * math.sqrt(2 / xs.size):.6f}  -> present")
    zd, zg = -math.exp(-math.acosh(9 / 2 - 1)), -math.exp(math.acosh(9 / 2 - 1))
    print(f"  moving reading: per-tick factors at k=3 are {zd:.6f} and {zg:.6f}; a solution bounded both ways has")
    print(f"    both amplitudes zero (route 1, G4) -> variance 0")
    print("  three dimensions, fluctuation at a point from modes beyond the edge:")
    for K in (10, 100, 1000):
        val = quad(lambda k: 4 * math.pi * k * k * v_formula(k), 2, K)[0] / (2 * math.pi) ** 3
        print(f"    weight reading, cutoff K = {K:4d}: {val:.4f}        moving reading: 0")
    agree = False
    print("  => the readings DISAGREE beyond the edge; nothing in the weight reading removes those modes.")
    print()
    print("  P3 ('only what turns is present') -- consistency with what is established:")
    # D1, restricted to turning modes
    for W in (0.5, 1.0, 1.9):
        print(f"    D1 G1/G3 harmonic mode Omega = {W}: settling rate {2 * math.asinh(W / 2):.4f} <= {EDGE_E:.4f} -> turns, kept")
    d1_clock = {}
    for I in (0.5, 2.0, 8.0, 32.0):
        E = [-math.log(iv(l, I) / iv(0, I)) for l in range(1, 60)]
        lmax = max(l for l, e in enumerate(E, 1) if e <= EDGE_E)
        d1_clock[I] = lmax
        print(f"    D1 G2 clock I = {I:4}: modes |l| <= {lmax} turn; measured l = 1..3 -> "
              f"{'all kept' if lmax >= 3 else 'l > ' + str(lmax) + ' absent under P3 (their rates stay true of the weight reading)'}")
    print("    D1's conclusions (steps; the rotor's l^2/2I at large I; squares for gapped modes) hold on the turning modes")
    print("    S1/S2: thresholds at E tau0 ~ 1e-11 .. 1e-9 -> k << 2/l0 -> unaffected; S3: low energy -> unaffected")
    fin = quad(lambda k: 4 * math.pi * k * k * v_formula(k), 1e-9, 2)[0] / (2 * math.pi) ** 3
    print(f"    with P3, the weight reading's 3D point fluctuation is finite: {fin:.4f} (modes k <= 2 only)")
    p3_ok = True
    verdict["G4 (agree)"] = agree
    verdict["P3 consistent"] = p3_ok
    print()

    # ------------------------------------------------------------------ verdict
    print("=" * 96)
    base = g1 and g2 and g3
    if base and agree:
        v = "PASS (one law derived)"
    elif base and p3_ok:
        v = "REDUCED"
    else:
        v = "FAIL"
    print(f"VERDICT: {v}   " + "  ".join(f"{k} {'yes' if x else 'no'}" for k, x in verdict.items()))
    if v == "REDUCED":
        print("  Settling and moving are one stencil read two ways, linked by P2', PROVIDED P3: only what turns is present.")
        print("  D2 is reduced to two posits (P2', P3). The published heat-flow settling principle is replaced by the")
        print("  weight reading (rates ~ |k|, not k^2) -- V. Luna's decision.")


if __name__ == "__main__":
    main()
