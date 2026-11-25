#!/usr/bin/env python3
"""S1 under bridge P2 -- the thresholds (a computation of predictions, not yet a test).

Pre-registration: ../preregs/S1_P2_thresholds_prereg.md (registered 2026-11-22, before this script).
Under P2 every particle has E^2 = p^2 + m^2 - a p^4, a = pi^2 / (3 E0^2)  (eta = -pi/6, non-reduced M_Pl);
a nucleus of A nucleons carries a/A^2.

  N  nuclei: the energy above which a nucleus sheds a nucleon on its own (P2's ceiling)
  P  protons: the photopion (GZK) threshold on the microwave background
  C1 control: reproduce Saveliev, Maccione & Sigl (arXiv:1101.2903) negative-eta bounds at 1e20 eV
  C2 control: the Lorentz-invariant photopion threshold

Leading order in a p^4 (E tau0 ~ 1e-9 here). Masses in eV. Runtime: seconds.
"""
import math

import numpy as np
from scipy.optimize import minimize_scalar

# ---------------------------------------------------------------- constants
h_eVs = 4.135667696e-15
tau0 = 1.351385e-43
E0 = h_eVs / tau0                      # eV
a_P2 = math.pi ** 2 / (3 * E0 ** 2)    # eV^-2
MPL = 1.220890e28                      # non-reduced Planck mass, eV (the papers' normalisation)
m_p, m_n, m_pi = 938.272e6, 939.565e6, 134.977e6
u = 931.494e6
kT_cmb = 8.617333e-5 * 2.7255          # eV

# separation energies (MeV), typed from standard nuclear mass tables (AME), as registered
NUC = {  # name: (A, S_n, S_p)
    "4He": (4, 20.578, 19.814), "12C": (12, 18.722, 15.957), "14N": (14, 10.553, 7.551),
    "16O": (16, 15.664, 12.128), "28Si": (28, 17.180, 11.585), "56Fe": (56, 11.197, 10.183),
}


# ---------------------------------------------------------------- N: break-up of a nucleus
def breakup_Q(A, S_MeV, mN):
    """Smallest a*p^4 at which A -> (A-1) + N opens (collinear; x = nucleon's momentum fraction).

    Opens when  N(x) = M_{A-1}^2/(1-x) + mN^2/x - M_A^2  <=  a p^4 D(x),
                D(x) = x^3 + (1-x)^3/(A-1)^2 - 1/A^2   (>= 0, zero at x = 1/A).
    """
    MA = A * u
    MA1 = MA - mN + S_MeV * 1e6
    Nf = lambda x: MA1 ** 2 / (1 - x) + mN ** 2 / x - MA ** 2
    Df = lambda x: x ** 3 + (1 - x) ** 3 / (A - 1) ** 2 - 1.0 / A ** 2
    best = (math.inf, None)
    for lo, hi in ((1e-9, 1.0 / A - 1e-9), (1.0 / A + 1e-9, 1 - 1e-9)):
        xs = np.linspace(lo, hi, 20001)
        r = np.array([Nf(x) / Df(x) if Df(x) > 0 and Nf(x) > 0 else np.inf for x in xs])
        i = int(np.argmin(r))
        a_, b_ = xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)]
        res = minimize_scalar(lambda x: Nf(x) / Df(x), bounds=(a_, b_), method="bounded",
                              options={"xatol": 1e-14})
        if res.fun < best[0]:
            best = (res.fun, res.x)
    return best  # (Q in eV^2, x at the minimum)


def ceiling(name, a):
    A, Sn, Sp = NUC[name]
    Qn, xn = breakup_Q(A, Sn, m_n)
    Qp, xp = breakup_Q(A, Sp, m_p)
    Q, ch, x = (Qn, "n", xn) if Qn < Qp else (Qp, "p", xp)
    return (Q / a) ** 0.25, ch, x, Q


# ---------------------------------------------------------------- P: photopion threshold
def photopion_eps(E, a):
    """Smallest head-on photon energy for p + gamma -> p + pi0 at proton energy E (eV)."""
    rhs = lambda y: m_p ** 2 / (1 - y) + m_pi ** 2 / y - m_p ** 2 + 3 * a * E ** 4 * y * (1 - y)
    ys = np.logspace(-8, math.log10(0.999999), 4001)
    i = int(np.argmin([rhs(y) for y in ys]))
    res = minimize_scalar(rhs, bounds=(ys[max(i - 1, 0)], ys[min(i + 1, len(ys) - 1)]),
                          method="bounded", options={"xatol": 1e-16})
    return res.fun / (4 * E), res.x


def main():
    print("S1 under bridge P2 -- thresholds.  Prereg: preregs/S1_P2_thresholds_prereg.md")
    print(f"E0 = h/tau0 = {E0:.6e} eV;  a = pi^2/(3 E0^2) = {a_P2:.6e} eV^-2;  eta = -a MPL^2 = {-a_P2 * MPL ** 2:.6f}"
          f"  (-pi/6 = {-math.pi / 6:.6f})\n")

    # ------------------------------------------------------------ C1
    print("=" * 96)
    print("C1  control: Saveliev et al. negative-eta bounds for a nucleus present at E (same code, their eta, MPL)")
    print("=" * 96)
    paper20 = {"4He": -7e-5, "16O": -2e-3, "56Fe": -3e-2}          # abstract, verbatim
    paper196 = {"4He": -3e-3, "16O": -7e-2, "56Fe": -1.0}          # summary of their Table 2, NOT verified
    c1 = True
    print(f"  {'nucleus':>7s} {'channel':>7s} {'x*':>7s} | {'eta_min at 1e20':>16s} {'paper':>8s} {'ratio':>6s} | "
          f"{'eta_min at 10^19.6':>18s} {'summary':>8s} {'ratio':>6s}")
    for name in ("4He", "16O", "56Fe"):
        _, ch, x, Q = ceiling(name, 1.0)
        e20 = -Q * MPL ** 2 / (1e20) ** 4
        e196 = -Q * MPL ** 2 / (10 ** 19.6) ** 4
        r20 = e20 / paper20[name]
        r196 = e196 / paper196[name]
        c1 &= (1 / 1.5) <= r20 <= 1.5
        print(f"  {name:>7s} {ch:>7s} {x:7.4f} | {e20:16.2e} {paper20[name]:8.0e} {r20:6.2f} | "
              f"{e196:18.2e} {paper196[name]:8.0e} {r196:6.2f}")
    print(f"  C1: {'PASS' if c1 else 'FAIL'} (each 1e20 eV bound within a factor 1.5; the 10^19.6 column is printed only)\n")

    # ------------------------------------------------------------ C2
    print("=" * 96)
    print("C2  control: Lorentz-invariant photopion threshold, eps * E = [(m_p + m_pi)^2 - m_p^2]/4")
    print("=" * 96)
    eps0, y0 = photopion_eps(1e20, 0.0)
    ref = ((m_p + m_pi) ** 2 - m_p ** 2) / 4
    rel = abs(eps0 * 1e20 - ref) / ref
    c2 = rel <= 1e-6
    print(f"  eps*E = {eps0 * 1e20:.6e} eV^2   analytic {ref:.6e}   rel err {rel:.1e}   (pion fraction {y0:.4f}, "
          f"m_pi/(m_p+m_pi) = {m_pi / (m_p + m_pi):.4f})")
    print(f"  for a typical microwave photon (2.7 kT = {2.7 * kT_cmb:.2e} eV): E_th = {ref / (2.7 * kT_cmb):.2e} eV -- the GZK cut")
    print(f"  C2: {'PASS' if c2 else 'FAIL'}\n")
    if not (c1 and c2):
        print("A control failed: the code is wrong. Stopping, as registered.")
        return

    # ------------------------------------------------------------ N
    print("=" * 96)
    print("N   P2's ceiling for each nucleus (spontaneous single-nucleon emission), beside P2-prime's")
    print("=" * 96)
    Ec_nucleon = math.sqrt(m_p * E0 / math.pi)
    reg = {"4He": 1.1e19, "16O": 2.5e19, "56Fe": 4.9e19}
    print(f"  {'nucleus':>7s} {'A':>3s} {'channel':>7s} {'x*':>7s} | {'P2 ceiling (eV)':>16s} {'registered':>11s} | "
          f"{'P2-prime ceiling':>16s} {'P2/P2-prime':>11s}")
    for name, (A, _, _) in NUC.items():
        E, ch, x, _ = ceiling(name, a_P2)
        Ep = A * Ec_nucleon
        rs = f"{reg[name]:11.1e}" if name in reg else f"{'':>11s}"
        print(f"  {name:>7s} {A:3d} {ch:>7s} {x:7.4f} | {E:16.3e} {rs} | {Ep:16.3e} {E / Ep:11.2f}")
    print("  P2: every nucleus up to iron breaks up below 1e20 eV; P2-prime: iron carries up to 1.7e20 eV.")
    print("  (Imported assumption, as in Saveliev et al.: above threshold the break-up is fast. Rate not computed.)\n")

    # ------------------------------------------------------------ P
    print("=" * 96)
    print("P   protons under P2: smallest head-on photon energy that can make a pion, vs proton energy")
    print("=" * 96)
    print(f"  {'E (eV)':>10s} {'eps_min (eV)':>13s} {'eps/kT_cmb':>11s} {'pion fraction':>14s}")
    Es = np.logspace(17, 21, 161)
    rows = [(E,) + photopion_eps(E, a_P2) for E in Es]
    for E in (1e17, 1e18, 3e18, 1e19, 4e19, 1e20, 1e21):
        eps, y = photopion_eps(E, a_P2)
        print(f"  {E:10.1e} {eps:13.3e} {eps / kT_cmb:11.1f} {y:14.4f}")
    Emin, epsmin, ymin = min(rows, key=lambda r: r[1])
    print(f"  smallest over all E: eps = {epsmin:.3e} eV = {epsmin / kT_cmb:.0f} kT at E = {Emin:.2e} eV  "
          f"(registered: ~0.03 eV, ~130 kT, near 3e18 eV)")
    print(f"  a microwave photon that energetic is suppressed by about exp(-{epsmin / kT_cmb:.0f}).")
    print("  => under P2, photopion production on the microwave background never opens: no GZK cut for protons.\n")

    # ------------------------------------------------------------ sensitivities
    print("=" * 96)
    print("Sensitivities (from D9; every P2 ceiling moves together)")
    print("=" * 96)
    print(f"  kappa in G = kappa l0 c^4/E0, from 1/2pi to 2pi: ceilings x {(1 / (2 * math.pi)) ** 0.25:.2f} .. {(2 * math.pi) ** 0.25:.2f}")
    print(f"  fermion first-order stencil (a x 4): ceilings x {4 ** -0.25:.3f}")
    print(f"  compositeness s <= 1 (a x s): ceilings x s^(-1/4)")


if __name__ == "__main__":
    main()
