#!/usr/bin/env python3
"""D1, route 1 -- do the quantum rules follow from a turning that jitters at each tick?

Pre-registration: ../preregs/D1_prereg.md (registered 2026-11-22, before this script was written).
Study II, derivation D1 in ../OPEN_QUESTIONS.md.

Units: tau0 = 1, energy measured as a rate of turning, EPS = one radian of turning (hbar = 1).

P1 (posit): the turning jitters at each tick -- its history is a classical random process in the count,
weighted over any stretch of ticks by exp(-sum S / EPS), S the settling form of one tick.

  G1  control, known answer: settling rate of a harmonic mode = 2 arcsinh(Omega/2)        [check]
  G2  steps: rates E_l of the simulated free-clock jitter vs -ln[I_l(I)/I_0(I)]            [check]
  G3  squares: displacement at a middle tick of simulated histories vs psi0^2 (and psi0)   [check]
  G4  audit: no quantum rule is used before it is obtained (reads this file's samplers)     [DECIDES]
  G5  the two bridges P2 / P2' printed side by side                                         [printed]

G1-G3 cannot fail except through an error: they follow from the transfer matrix of a positive kernel
and the stationary measure of a one-dimensional chain. G4 decides. Both bridges stay in play (V. Luna,
2026-11-22); this script does not choose between them.

Runtime: about six minutes. Seeded; prints everything it uses.

RUN HISTORY (both runs kept; nothing below the first run's output was rewritten):
  run 1 (2026-11-22, output d1_jitter_out_run1.txt): VERDICT FAIL -- G1 PASS, G2 FAIL, G3 PASS, G4 FAIL.
    G4: the substring check matched "eigh" inside the word "weight" in the two sampler docstrings;
        neither sampler calls any diagonalisation (a defect of the check, not of the samplers).
    G2: (a) I = 0.5, l = 3 had no tick above 10 sigma -- too few walkers for the registered window;
        (b) I = 2, l = 2 pull 3.59. Diagnosed separately: numpy's von Mises sampler matches I_l/I_0 to
        <1 sigma over 2e8 draws, and over eight independent seeds at I = 2 the fit is unbiased and the
        jackknife errors are right or conservative (spread/error 0.63-1.08) -- a fluctuation.
  run 2 (declared before running): the audit reads identifiers through the syntax tree, not substrings;
    the clock walk runs batch by batch (same statistics, less memory) and N at I = 0.5 is raised to 4e7
    so l = 3 has a fit window. Gates, thresholds, predictions and seed unchanged. Run 2's verdict is
    accepted whichever way it falls.
"""
import ast
import inspect
import math
import sys
import time

import numpy as np
from scipy.linalg import eigh
from scipy.special import iv
from scipy.stats import kstest, norm

EPS = 1.0
SEED = 20261122
T0 = time.time()


# =====================================================================================================
# P1 -- THE JITTER.  The settling form of one tick, and the samplers.
# The samplers below may use ONLY these action functions and a random generator (checked in G4).
# =====================================================================================================
def S_clock(I, a, b):
    """Settling form of one tick for the free clock (V = 0): I [1 - cos(b - a)]."""
    return I * (1.0 - np.cos(b - a))


def S_mode(Omega, x, y, M=1.0):
    """Settling form of one tick for a gapped (harmonic) mode, potential split evenly over the two ticks."""
    return 0.5 * M * (y - x) ** 2 + 0.25 * M * Omega ** 2 * (x ** 2 + y ** 2)


def clock_walk(I, N, nmax, B, rng, lmax=3):
    """Forward jitter of N clocks for nmax ticks.

    The step weight exp(-S_clock/EPS) = const * exp((I/EPS) cos d) is a von Mises density of
    concentration I/EPS, read off S_clock: the coefficient of cos d in -S_clock/EPS.
    Returns per-batch means and the full-sample error of cos(l * displacement) at each tick.
    """
    kappa = (S_clock(I, 0.0, math.pi) - S_clock(I, 0.0, 0.0)) / (2.0 * EPS)    # = I/EPS, from S
    nb = N // B
    Cb = np.zeros((lmax + 1, nmax + 1, B))
    sq = np.zeros((lmax + 1, nmax + 1))
    Cb[:, 0, :] = 1.0
    for b in range(B):
        disp = np.zeros(nb)
        for n in range(1, nmax + 1):
            disp += rng.vonmises(0.0, kappa, nb)
            for l in range(1, lmax + 1):
                c = np.cos(l * disp)
                Cb[l, n, b] = c.mean()
                sq[l, n] += np.sum(c * c)
    mean = Cb.mean(axis=2)
    sig = np.sqrt(np.maximum(sq / (nb * B) - mean ** 2, 0.0)) / math.sqrt(nb * B)
    return Cb, sig


def heatbath_middle_tick(Omega, chains, L, burn, sweeps, rng):
    """Histories of a gapped mode on a periodic stretch of L ticks, drawn by local heat-bath updates.

    Each update needs only the two one-tick actions touching a site; because S_mode is quadratic, the
    conditional weight exp(-f/EPS) is Gaussian, with its coefficients read off f at x = -1, 0, +1.
    Returns the displacement at the middle tick after every sweep, shape (sweeps, chains).
    """
    x = np.zeros((chains, L))
    mid = L // 2
    out = np.empty((sweeps, chains))
    for s in range(burn + sweeps):
        for parity in (0, 1):
            idx = np.arange(parity, L, 2)
            xl = x[:, (idx - 1) % L]
            xr = x[:, (idx + 1) % L]
            f = lambda u: S_mode(Omega, xl, u) + S_mode(Omega, u, xr)
            f0, fp, fm = f(0.0), f(1.0), f(-1.0)
            A = 0.5 * (fp + fm - 2.0 * f0)          # coefficient of u^2
            Bc = 0.5 * (fp - fm)                    # coefficient of u
            mean = -Bc / (2.0 * A)
            sd = np.sqrt(EPS / (2.0 * A))
            x[:, idx] = mean + sd * rng.standard_normal(mean.shape)
        if s >= burn:
            out[s - burn] = x[:, mid]
    return out


# =====================================================================================================
# COMPARISON COLUMNS ONLY -- kernel diagonalisation and closed forms. Never called by a sampler.
# =====================================================================================================
def comparison_mode_kernel(Omega, M=1.0, xmax=12.0, npts=1601):
    x = np.linspace(-xmax, xmax, npts)
    h = x[1] - x[0]
    X, Y = np.meshgrid(x, x, indexing="ij")
    K = np.exp(-S_mode(Omega, X, Y, M) / EPS) * h
    asym = np.max(np.abs(K - K.T))
    w, v = eigh(K, subset_by_index=[npts - 2, npts - 1])
    lam0, lam1 = w[1], w[0]
    psi0 = np.abs(v[:, 1])
    rate = -math.log(lam1 / lam0)
    d2 = psi0 ** 2 / np.sum(psi0 ** 2 * h)
    d1 = psi0 / np.sum(psi0 * h)
    var2 = np.sum(x ** 2 * d2 * h)
    var1 = np.sum(x ** 2 * d1 * h)
    return rate, var2, var1, asym


def comparison_clock_rates(I, lmax=3):
    return [-math.log(iv(l, I / EPS) / iv(0, I / EPS)) for l in range(1, lmax + 1)]


def comparison_clock_kernel_min_eig(I, npts=256):
    a = np.linspace(0, 2 * np.pi, npts, endpoint=False)
    K = np.exp(-S_clock(I, a[:, None], a[None, :]) / EPS)
    w = np.linalg.eigvalsh(K)
    return np.max(np.abs(K - K.T)), w.min() / w.max()


def fit_rate(C, sig, window):
    """Weighted least squares of -ln C(n) = E n through the origin (C(0) = 1 exactly)."""
    n = np.array(window, dtype=float)
    c = C[window]
    w = (c / sig[window]) ** 2
    return float(np.sum(w * n * (-np.log(c))) / np.sum(w * n * n))


# =====================================================================================================
def main():
    rng = np.random.default_rng(SEED)
    verdict = {}
    print("D1 route 1 -- a turning that jitters at each tick.  Prereg: preregs/D1_prereg.md")
    print(f"units tau0 = 1, EPS = {EPS} (one radian of turning), seed {SEED}\n")

    # ------------------------------------------------------------------ G1
    print("=" * 100)
    print("G1  control (known answer): settling rate of a harmonic mode vs 2 arcsinh(Omega/2)   [check]")
    print("=" * 100)
    print(f"  {'Omega':>6s} {'kernel rate':>14s} {'2 arcsinh(W/2)':>16s} {'rel err':>10s} {'2 arcsin(W/2) [P2-prime]':>26s} {'|K-K^T|':>9s}")
    g1 = True
    for W in (0.5, 1.0, 1.9):
        rate, _, _, asym = comparison_mode_kernel(W)
        ref = 2 * math.asinh(W / 2)
        rel = abs(rate - ref) / ref
        g1 &= rel <= 1e-10
        print(f"  {W:6.2f} {rate:14.9f} {ref:16.9f} {rel:10.1e} {2 * math.asin(W / 2):26.9f} {asym:9.1e}")
    print(f"  registered: 0.494933 (0.5), 0.962424 (1.0); P2-prime 0.505361, 1.047198")
    verdict["G1"] = g1
    print(f"  G1: {'PASS' if g1 else 'FAIL'} (rel err <= 1e-10 at all three)\n")
    if not g1:
        print("G1 failed: the code is wrong. Stopping, as registered.")
        sys.exit(1)

    # ------------------------------------------------------------------ G2
    print("=" * 100)
    print("G2  steps: rates of the simulated free-clock jitter vs -ln[I_l(I)/I_0(I)]   [check]")
    print("=" * 100)
    print("  R1 (no gate registered; printed): the clock kernel exp(-S/EPS) is symmetric and positive")
    for I in (0.5, 2.0, 8.0):
        asym, ratio = comparison_clock_kernel_min_eig(I)
        print(f"    I = {I:4.1f}: |K - K^T| = {asym:.1e}, min/max eigenvalue = {ratio:.3e}")
    runs = {0.5: (40_000_000, 8), 2.0: (4_000_000, 20), 8.0: (2_000_000, 80), 32.0: (1_000_000, 320)}
    B = 20
    print(f"\n  forward walk, von Mises steps of concentration I/EPS; {B} batches, jackknife errors;")
    print("  fit window: ticks n >= 1 with C_l(n) > 10 sigma.  I = 32 is an addition for the classical limit.\n")
    print(f"  {'I':>5s} {'l':>2s} {'N':>9s} {'window':>9s} {'E measured':>12s} {'+-':>9s} {'E predicted':>12s} {'pull':>6s} {'EPS l^2/2I':>11s}")
    g2 = True
    E1I = {}
    for I, (N, nmax) in runs.items():
        Cb, sig = clock_walk(I, N, nmax, B, rng)
        pred = comparison_clock_rates(I)
        for l in (1, 2, 3):
            C = Cb[l].mean(axis=1)
            window = [n for n in range(1, nmax + 1) if C[n] > 10 * sig[l, n]]
            if not window:
                print(f"  {I:5.1f} {l:2d} {N:9d}   (no tick above 10 sigma)")
                if I in (0.5, 2.0, 8.0):
                    g2 = False
                continue
            E = fit_rate(C, sig[l], window)
            jk = []
            for b in range(B):
                Cm = (Cb[l].sum(axis=1) - Cb[l][:, b]) / (B - 1)
                if np.all(Cm[window] > 0):
                    jk.append(fit_rate(Cm, sig[l] * math.sqrt(B / (B - 1)), window))
            jk = np.array(jk)
            err = math.sqrt((len(jk) - 1) / len(jk) * np.sum((jk - jk.mean()) ** 2))
            pull = (E - pred[l - 1]) / err
            if I in (0.5, 2.0, 8.0):
                g2 &= abs(pull) <= 3.0
            if l == 1:
                E1I[I] = (E * I / EPS, err * I / EPS, pred[0] * I / EPS)
            print(f"  {I:5.1f} {l:2d} {N:9d} {window[0]:>4d}-{window[-1]:<4d} {E:12.6f} {err:9.6f} {pred[l - 1]:12.6f} {pull:6.2f} {EPS * l * l / (2 * I):11.6f}")
        print(f"        ({time.time() - T0:.0f} s)")
    print("\n  classical limit: E_1 * I/EPS should approach 1/2 (spacing EPS/2I -> 0 as EPS -> 0)")
    for I, (m, e, p) in E1I.items():
        print(f"    I = {I:5.1f}: measured {m:.4f} +- {e:.4f}   predicted {p:.4f}   |m - 1/2| = {abs(m - 0.5):.4f}")
    dev = [abs(E1I[I][0] - 0.5) for I in (2.0, 8.0, 32.0)]
    approach = dev[0] > dev[1] > dev[2]
    print(f"    operationalised at run time: |E_1 I - 1/2| falls monotonically over I = 2, 8, 32 -> {approach}")
    for I in (128.0, 512.0):
        print(f"    (closed form only) I = {I:5.0f}: E_1 * I = {comparison_clock_rates(I)[0] * I:.5f}")
    g2 &= approach
    verdict["G2"] = g2
    print(f"  G2: {'PASS' if g2 else 'FAIL'} (all registered |pull| <= 3, and the approach to 1/2)\n")

    # ------------------------------------------------------------------ G3
    print("=" * 100)
    print("G3  squares: displacement at a middle tick of simulated histories vs psi0^2 and psi0   [check]")
    print("=" * 100)
    g3 = True
    chains, L, burn, sweeps = 10000, 64, 500, 1500
    for W in (0.5, 1.0):
        xs = heatbath_middle_tick(W, chains, L, burn, sweeps, rng)
        # integrated autocorrelation time of the middle-tick displacement, over sweeps
        xc = xs - xs.mean()
        var = np.mean(xc * xc)
        tau = 0.5
        for lag in range(1, 300):
            r = np.mean(xc[:-lag] * xc[lag:]) / var
            if r <= 0.0:
                break
            tau += r
        thin = int(math.ceil(10 * tau))
        samp = xs[::thin].ravel()
        _, var2, var1, _ = comparison_mode_kernel(W)
        ana = EPS / (2 * W * math.sqrt(1 + W * W / 4))
        p2 = kstest(samp, norm(scale=math.sqrt(var2)).cdf).pvalue
        p1 = kstest(samp, norm(scale=math.sqrt(var1)).cdf).pvalue
        sv = samp.var()
        sv_err = sv * math.sqrt(2.0 / len(samp))
        ok = (p2 > 0.01) and (p1 < 1e-6) and (len(samp) >= 1e5)
        g3 &= ok
        print(f"  Omega = {W}: tau_int = {tau:.2f} sweeps, thinned every {thin} -> {len(samp)} samples ({chains} independent chains, L = {L})")
        print(f"    sample variance {sv:.6f} +- {sv_err:.6f}   | psi0^2: {var2:.6f} (closed form {ana:.6f})   | psi0: {var1:.6f}")
        print(f"    KS vs psi0^2: p = {p2:.3f}    KS vs psi0: p = {p1:.1e}    -> {'PASS' if ok else 'FAIL'}")
        print(f"        ({time.time() - T0:.0f} s)")
    verdict["G3"] = g3
    print(f"  G3: {'PASS' if g3 else 'FAIL'}\n")

    # ------------------------------------------------------------------ G4
    print("=" * 100)
    print("G4  audit: is any quantum rule used before it is obtained?   [DECIDES]")
    print("=" * 100)
    # identifiers (names, attributes, called functions) read through the syntax tree; docstrings ignored
    forbidden = {"eigh", "eigvalsh", "eigvals", "eig", "linalg", "iv", "kstest", "norm", "asinh",
                 "arcsinh", "asin", "arcsin"}
    g4 = True
    for f, uses in ((clock_walk, "S_clock"), (heatbath_middle_tick, "S_mode")):
        tree = ast.parse(inspect.getsource(f))
        names = set()
        cplx = False
        for node in ast.walk(tree):
            if isinstance(node, ast.Name):
                names.add(node.id)
            elif isinstance(node, ast.Attribute):
                names.add(node.attr)
            elif isinstance(node, ast.Constant) and isinstance(node.value, complex):
                cplx = True
        hits = sorted(n for n in names if n in forbidden or n.startswith("psi") or n.startswith("comparison_"))
        ok = (not hits) and (not cplx) and (uses in names)
        g4 &= ok
        print(f"  sampler {f.__name__:22s}: forbidden identifiers {hits or 'none'}; complex numbers {cplx};"
              f" draws from {uses} -> {'clean' if ok else 'FAIL'}")
    print("  inputs, gate by gate:")
    print("    G1  S_mode -> kernel exp(-S/EPS) on a grid; its top two eigenvalues (comparison column = the gate's")
    print("        own subject: a known closed form); no sampler.")
    print("    G2  S_clock -> von Mises concentration read from S; random steps; cos(l * displacement) averaged.")
    print("        Bessel ratios appear only as the prediction column.")
    print("    G3  S_mode -> Gaussian conditionals read from S at three points; random draws; the displacement")
    print("        at tick L/2 recorded.  psi0 (from diagonalisation) appears only inside the KS comparison.")
    print("    No wavefunction, operator spectrum, squared amplitude or second time enters any sampler.")
    print("    The heat-bath's sweep index counts sampler iterations; it is not a time in the model. G3 measures")
    print("    a property of P1's weights over a stretch of ticks, which does not depend on the sampler.")
    print("    Note for R3: the square arises at a tick weighted from BOTH sides of the stretch. A forward-only")
    print("    weighting, read at its latest tick, gives psi0 -- G3's control column, which measurement rejects.")
    print("    The bridge (P2 or P2') is not used by G1-G4.")
    verdict["G4"] = g4
    print(f"  G4 (automated part): {'PASS' if g4 else 'FAIL'}  -- the full read of this file is recorded with the results\n")

    # ------------------------------------------------------------------ G5
    print("=" * 100)
    print("G5  the two bridges, side by side (printed; measurement decides between them)")
    print("=" * 100)
    print(f"  {'w_k tau0':>9s} | {'P2: rad/tick':>13s} {'v_g/c':>7s} | {'P2-prime: rad/tick':>19s} {'v_g/c':>7s}")
    for xk in (0.1, 0.5, 1.0, 1.5, 1.9, 2.0, 2.5):
        a = 2 * math.asinh(xk / 2); va = 1 / math.sqrt(1 + xk * xk / 4)
        if xk < 2:
            b = 2 * math.asin(xk / 2); vb = 1 / math.sqrt(1 - xk * xk / 4)
            bs = f"{b:19.6f} {vb:7.4f}"
        elif xk == 2:
            bs = f"{math.pi:19.6f} {'inf':>7s}"
        else:
            bs = f"{'no real rate':>19s} {'-':>7s}"
        print(f"  {xk:9.2f} | {a:13.6f} {va:7.4f} | {bs}")
    print("  P2 : slower than light at high energy, a real rate at every k.")
    print("  P2': faster than light, the ceiling pi per tick at w_k tau0 = 2, no real rate beyond k = 2/l0.\n")

    # ------------------------------------------------------------------ verdict
    print("=" * 100)
    allpass = all(verdict.values())
    print("VERDICT: " + ("PASS" if allpass else "FAIL") + "   " + "  ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in verdict.items()))
    if allpass:
        print("  D1 by route 1 is REDUCED TO TWO POSITS: P1 (the jitter) and a bridge (P2 or P2', both in play).")
        print("  R1, R2 and R3 (one tick, slowest mode) obtained from P1; R4 enters through the bridge. Not 'derived'.")
    print(f"  ({time.time() - T0:.0f} s)")


if __name__ == "__main__":
    main()
