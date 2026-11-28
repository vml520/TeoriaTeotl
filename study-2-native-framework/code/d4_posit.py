#!/usr/bin/env python3
"""D4, route 8 -- V. Luna's identity as a stated posit (ASSUMED): near a concentration of turning each cell is squeezed in space and
stretched in time by ONE factor, per direction. Its consequences against light bending, the radar echo delay and Mercury's perihelion.

Pre-registration: ../preregs/D4_route8_prereg.md (registered 2026-11-28, before this script).
Metric in isotropic form ds^2 = -A(r) dt^2 + B(r) (dr^2 + r^2 dOmega^2), A = f^2, B = h^2, U = m/r (m = GM/c^2, units c = 1).
PPN parameters read from the expansion of A and B in U; checked by integrating geodesics directly (perihelion and light deflection) at
m/a = 1e-4..1e-3, extrapolated. Standalone. Runtime: seconds.

RUN NOTE (2026-11-28): the first run's HARNESS FAILED (V1's perihelion integral gave NaN: near the turning points cos(chi) rounds to 1,
  so G = 0/0); output kept as d4_posit_out_run1_harnessNaN.txt, nothing read from it. Fixed BEFORE any result was read (integrate on
  [1e-4, pi - 1e-4] plus the two end slivers; the analysis unchanged), then rerun: the harness passes (geodesic coefficients within 0.03%
  of the formulas; the textbook control 1.0003 / 1.0000).
  V1 compounding, per direction PASSES (gamma = beta = 1: light bending 1.7505", Cassini, Mercury 42.98"/century). V2 linear FAILS Mercury
  (beta = 1/2: 50.14"). V3 per volume FAILS (gamma = 1/3: 1.167", Cassini, 23.88"). C passes. V1's pass is an IDENTITY of its form (the
  exponential metric has gamma = beta = 1 by expansion): the test settles WHICH reading of V. Luna's identity survives measurement, not a
  derivation; G is matched. Post hoc (d4_posit_strong.py): V1 has no horizon and a photon-ring shadow 2e m = 4.6% larger than the textbook's.
"""
import numpy as np
from scipy.integrate import quad

READINGS = {
    "V1 compounding, per direction": (lambda U: np.exp(-2 * U), lambda U: np.exp(2 * U)),
    "V2 linear, per direction": (lambda U: (1 - U) ** 2, lambda U: (1 - U) ** -2),
    "V3 per volume (known-wrong control)": (lambda U: np.exp(-2 * U), lambda U: np.exp(2 * U / 3)),
    "C  Schwarzschild, isotropic (known-right control)": (lambda U: ((1 - U / 2) / (1 + U / 2)) ** 2, lambda U: (1 + U / 2) ** 4),
}
DEFL_GR, MERC_GR = 1.7505, 42.98      # arcsec at the Sun's limb; arcsec per century (the textbook 1PN values)
CASSINI, CASSINI_ERR = 2.1e-5, 2.3e-5


def ppn(A, B, h=1e-4):
    a1 = (A(h) - A(-h)) / (2 * h); a2 = (A(h) - 2 * A(0) + A(-h)) / (2 * h * h)
    b1 = (B(h) - B(-h)) / (2 * h)
    gamma = b1 / 2; beta = a2 / 2          # A = 1 - 2U + 2 beta U^2 ; B = 1 + 2 gamma U
    return -a1 / 2, gamma, beta            # first-order redshift coefficient (should be 1), gamma, beta


def perihelion_shift(A, B, m, a=1.0, e=0.2):
    rp, ra = a * (1 - e), a * (1 + e)
    Ap, Aa, Bp, Ba = A(m / rp), A(m / ra), B(m / rp), B(m / ra)
    M = np.array([[1 / Ap, -1 / (Bp * rp * rp)], [1 / Aa, -1 / (Ba * ra * ra)]])
    E2, L2 = np.linalg.solve(M, np.ones(2)); L = np.sqrt(L2)
    def integrand(chi):
        r = 0.5 * (rp + ra) - 0.5 * (ra - rp) * np.cos(chi)
        F = E2 / A(m / r) - L2 / (B(m / r) * r * r) - 1.0
        G = F / ((r - rp) * (ra - r))
        return (L / (B(m / r) * r * r)) * np.sqrt(B(m / r)) / np.sqrt(G)        # dphi/dr * dr/dchi, sqrt factors cancelled
    # harness fix (2026-11-28, before any result was read): near the turning points cos(chi) rounds to 1 and G became 0/0 (NaN, seen for V1);
    # integrate on [d, pi - d] and add the two end slivers d * f (the integrand is smooth there; error ~1e-13 rad)
    d = 1e-4
    val, _ = quad(integrand, d, np.pi - d, epsabs=1e-14, epsrel=1e-14, limit=400)
    val += d * (integrand(d) + integrand(np.pi - d))
    return 2 * val - 2 * np.pi


def deflection(A, B, m, b=1.0):
    # closest approach r0: 1/A(r0) = b^2/(B(r0) r0^2); substitution r = r0 / x, x in (0, 1]
    from scipy.optimize import brentq
    r0 = brentq(lambda r: 1 / A(m / r) - b * b / (B(m / r) * r * r), 0.5 * b, 2 * b)
    def integrand(th):
        # x = r0 / r = sin(th): dx / sqrt(1 - x^2) = dth removes the turning-point singularity; flat space gives exactly 1
        x = np.sin(th); r = r0 / x
        F = 1 / A(m / r) - b * b / (B(m / r) * r * r)
        return b / (B(m / r) * r * r) * np.sqrt(B(m / r)) / np.sqrt(F / (1 - x * x)) * (r0 / (x * x))
    val, _ = quad(integrand, 1e-12, np.pi / 2 - 1e-12, epsabs=1e-14, epsrel=1e-13, limit=400)
    return 2 * val - np.pi


def coeffs(A, B):
    ms = np.array([1e-4, 2e-4, 4e-4, 8e-4]); a, e = 1.0, 0.2
    per = np.array([perihelion_shift(A, B, m, a, e) / (6 * np.pi * m / (a * (1 - e * e))) for m in ms])
    dfl = np.array([deflection(A, B, m) / (4 * m) for m in ms])
    cp = np.polyval(np.polyfit(ms, per, 1), 0.0); cd = np.polyval(np.polyfit(ms, dfl, 1), 0.0)
    return float(cp), float(cd)


def main():
    print("D4 route 8: V. Luna's identity as a stated posit (ASSUMED).  Prereg: preregs/D4_route8_prereg.md\n")
    ok_harness = True; rows = {}
    for name, (A, B) in READINGS.items():
        red, g, be = ppn(A, B)
        per_formula = (2 + 2 * g - be) / 3; dfl_formula = (1 + g) / 2
        per_num, dfl_num = coeffs(A, B)
        agree = abs(per_num / per_formula - 1) < 0.01 and abs(dfl_num / dfl_formula - 1) < 0.01
        ok_harness &= agree
        if name.startswith("C"):
            ok_harness &= abs(per_num - 1) < 0.01 and abs(dfl_num - 1) < 0.01
        rows[name] = (red, g, be, per_formula, dfl_formula, per_num, dfl_num, agree)
    print(f"HARNESS (geodesics integrated directly vs the parameter formulas, and the textbook control = 1): "
          f"{'pass' if ok_harness else 'FAIL -- nothing below is read'}\n")
    for name, (red, g, be, pf, df, pn, dn, agree) in rows.items():
        T1 = DEFL_GR * df; T2 = g - 1; T3 = MERC_GR * pf
        p0 = abs(red - 1) < 1e-6; p1 = abs(T1 / DEFL_GR - 1) < 1e-3; p2 = abs(T2 - CASSINI) < 2 * CASSINI_ERR; p3 = abs(T3 - MERC_GR) < 1.0
        print(f"{name}:")
        print(f"   gamma = {g:.6f}, beta = {be:.6f}; redshift coefficient {red:.6f}; geodesic check: perihelion coefficient "
              f"{pn:.5f} (formula {pf:.5f}), deflection coefficient {dn:.5f} (formula {df:.5f}) -> {'agree' if agree else 'DISAGREE'}")
        print(f"   T0 redshift {'pass' if p0 else 'FAIL'}; T1 light bending {T1:.4f}\" ({'pass' if p1 else 'FAIL'}); T2 Cassini gamma - 1 = "
              f"{T2:+.2e} ({'pass' if p2 else 'FAIL'}); T3 Mercury {T3:.2f}\"/century ({'pass' if p3 else 'FAIL'})")
        print(f"   -> {'PASSES' if (p0 and p1 and p2 and p3) else 'FAILS'}\n")


if __name__ == "__main__":
    main()
