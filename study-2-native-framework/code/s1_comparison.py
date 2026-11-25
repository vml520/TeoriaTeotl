#!/usr/bin/env python3
"""S1 -- the comparison with composition data, for both bridges (P2 and P2').

Pre-registration: ../preregs/S1_comparison_prereg.md (with Amendments 1 and 2, all before this script).
Data: Pierre Auger Collaboration, Phys. Rev. D 111, 022003 (2025), arXiv:2406.06319, Table IV
(<Xmax>, sigma(Xmax) per bin; read from the typeset appendix, p. 27), and Fig. 16 (read by eye, Sibyll 2.3d).
Conversion: Abreu et al., JCAP 02 (2013) 026, with EPOS-LHC / QGSJetII-04 parameters as implemented in
astrotools (ICRC'15 set "[4]"; GAP-2014-083 set "[5]" printed as a sensitivity check).

Conditions (exact for any mixture on the allowed set; Nuclei heavier than iron taken as absent):
  P2'  (a) <lnA> >= ln A_min          (b) s2 <= (ln56 - <lnA>)(<lnA> - ln A_min)
  P2   (c) s2 <= <lnA>(ln56 - <lnA>)  (d) if <lnA> < ln A_L: s2 >= <lnA>(ln A_L - <lnA>)
       (e) above iron's break-up ceiling: <lnA> = 0  (only protons)
Violation: beyond the bound by > 3 sigma (stat (+) the systematic side favourable to the bridge).
A bridge is REFUTED if some bin above 3e18 eV violates one of its conditions under EVERY model.
Ceilings at each bin's energy lowered by 14% (Auger's energy-scale systematic). kappa = 1, s = 1.
Runtime: a few seconds.
"""
import math

import numpy as np
from scipy.optimize import minimize_scalar

LN56 = math.log(56.0)
ESHIFT = 0.86

# ------------------------------------------------------------------ data: Table IV (verified, PDF p. 27)
# lgE, <Xmax>, stat, sys+, sys-, sigma, stat, sys+, sys-
T4 = [
    (18.55, 757.0, 0.5, 7.7, 9.6, 48.8, 0.6, 9.1, 4.8), (18.65, 758.8, 0.5, 7.8, 9.2, 46.3, 0.6, 8.7, 4.8),
    (18.75, 759.5, 0.5, 7.9, 8.8, 43.4, 0.7, 8.3, 4.8), (18.85, 761.8, 0.5, 8.0, 8.5, 39.7, 0.6, 8.0, 4.8),
    (18.95, 765.7, 0.5, 8.2, 8.2, 38.4, 0.7, 7.6, 4.8), (19.05, 770.0, 0.6, 8.4, 7.9, 38.8, 1.0, 7.3, 4.8),
    (19.15, 769.9, 0.6, 8.7, 7.7, 34.0, 0.8, 7.1, 4.8), (19.25, 774.0, 0.8, 9.1, 7.5, 33.2, 0.9, 7.0, 4.8),
    (19.35, 774.7, 0.9, 9.5, 7.4, 30.7, 1.2, 6.9, 4.8), (19.45, 775.3, 1.0, 10.0, 7.3, 27.3, 1.6, 6.8, 4.8),
    (19.55, 778.6, 1.3, 10.5, 7.3, 26.3, 1.3, 6.8, 4.8), (19.64, 783.2, 1.4, 11.0, 7.3, 24.2, 1.8, 6.8, 4.8),
    (19.74, 787.2, 2.0, 11.6, 7.5, 20.7, 1.4, 6.8, 4.8), (19.85, 794.5, 3.6, 12.2, 7.8, 25.1, 3.9, 6.8, 4.8),
    (20.00, 793.9, 4.5, 13.1, 8.3, 21.8, 5.4, 6.8, 4.8),
]
# Sibyll 2.3d read off Fig. 16 (Amendment 2): lgE -> (<lnA>, s2); reading uncertainty 0.15 / 0.25
SIB = {18.55: (1.3, 0.2), 18.75: (1.7, 0.1), 18.95: (1.9, 0.0), 19.15: (2.15, -0.1), 19.35: (2.6, -0.1),
       19.45: (2.75, -0.1), 19.55: (2.85, -0.15), 19.64: (2.9, -0.2), 19.74: (2.85, -0.3), 19.85: (2.9, -0.25),
       20.00: (3.2, -0.2)}
SIB_READ = (0.15, 0.25)
FIG16 = {"EPOS-LHC": {18.55: 1.0, 19.15: 1.8, 19.45: 2.45, 19.64: 2.6, 19.74: 2.55, 20.00: 2.95},
         "QGSJetII-04": {18.55: 0.4, 19.15: 1.15, 19.45: 1.65, 19.64: 1.85, 19.74: 1.8, 20.00: 2.1}}

# (X0, D, xi, delta, p0, p1, p2, a0, a1, b)
PAR4 = {"EPOS-LHC": (806.1, 55.6, 0.15, 0.83, 3284, -260, 132, -0.462, -0.0008, 0.059),
        "QGSJetII-04": (790.4, 54.4, -0.31, 0.24, 3738, -375, -21, -0.397, 0.0008, 0.046)}
PAR5 = {"EPOS-LHC": (806.1, 56.3, 0.47, 1.15, 3270, -261, 149, -0.459, -0.0005, 0.058),
        "QGSJetII-04": (790.4, 54.4, -0.33, 0.69, 3702, -369, 83, -0.396, 0.0010, 0.045)}


def convert(par, lgE, X, S):
    X0, D, xi, de, p0, p1, p2, a0, a1, b = par
    l = lgE - 19.0
    Xp = X0 + D * l
    fE = xi - D / math.log(10) + de * l
    sp2 = p0 + p1 * l + p2 * l * l
    a = a0 + a1 * l
    mu = (X - Xp) / fE
    V = (S * S - sp2 * (1 + a * mu + b * mu * mu)) / (fE * fE + b * sp2)
    return mu, V, math.sqrt(sp2)


# ------------------------------------------------------------------ ceilings
m_p, m_n, u = 938.272e6, 939.565e6, 931.494e6
E0 = 4.135667696e-15 / 1.351385e-43
a_P2 = math.pi ** 2 / (3 * E0 ** 2)
EC_NUCLEON = math.sqrt(m_p * E0 / math.pi)        # P2' per-nucleon ceiling


def breakup_Q(A, S_MeV, mN):
    MA = A * u
    MA1 = MA - mN + S_MeV * 1e6
    Nf = lambda x: MA1 ** 2 / (1 - x) + mN ** 2 / x - MA ** 2
    Df = lambda x: x ** 3 + (1 - x) ** 3 / (A - 1) ** 2 - 1.0 / A ** 2
    best = math.inf
    for lo, hi in ((1e-9, 1.0 / A - 1e-9), (1.0 / A + 1e-9, 1 - 1e-9)):
        xs = np.linspace(lo, hi, 4001)
        r = np.array([Nf(x) / Df(x) if Df(x) > 0 and Nf(x) > 0 else np.inf for x in xs])
        i = int(np.argmin(r))
        res = minimize_scalar(lambda x: Nf(x) / Df(x), bounds=(xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)]),
                              method="bounded", options={"xatol": 1e-13})
        best = min(best, res.fun)
    return best


P2_CEIL = {A: min((breakup_Q(A, 8.0, m_n) / a_P2) ** 0.25, (breakup_Q(A, 8.0, m_p) / a_P2) ** 0.25)
           for A in range(4, 57)}


def lnAmin_P2p(E, kappa=1.0):
    return max(0.0, math.log(E / (EC_NUCLEON * kappa ** 0.25)))


def AL_P2(E, kappa=1.0, Amax=56):
    for A in range(4, Amax + 1):
        if P2_CEIL[A] * kappa ** 0.25 > E:
            return A
    return None


# ------------------------------------------------------------------ conditions -> margins (>= 0 satisfied)
def margins(mu, V, E, kappa=1.0):
    out = {}
    lm = lnAmin_P2p(E, kappa)
    out["P2' (a)"] = mu - lm
    out["P2' (b)"] = (LN56 - mu) * (mu - lm) - V
    out["P2 (c)"] = mu * (LN56 - mu) - V
    AL = AL_P2(E, kappa)
    if AL is None:
        out["P2 (e)"] = -mu
    else:
        lAL = math.log(AL)
        out["P2 (d)"] = (V - mu * (lAL - mu)) if mu < lAL else 0.0
    return out


def evaluate(par, row, kappa=1.0, conv_shift=1.0):
    lgE, X, Xs, Xu, Xd, S, Ss, Su, Sd = row
    E = 10 ** lgE * ESHIFT
    lgc = lgE + math.log10(conv_shift)
    f = lambda x, s: margins(*convert(par, lgc, x, s)[:2], E, kappa)
    nom = f(X, S)
    dX, dS = f(X + Xs, S), f(X, S + Ss)
    corners = [f(X + Xu, S + Su), f(X + Xu, S - Sd), f(X - Xd, S + Su), f(X - Xd, S - Sd)]
    res = {}
    for k, m in nom.items():
        st = math.hypot(dX[k] - m, dS[k] - m)
        fav = max(c[k] for c in corners)
        sy = max(0.0, fav - m)
        tot = math.hypot(st, sy)
        res[k] = (m, (-m / tot) if (m < 0 and tot > 0) else 0.0)
    return res


def evaluate_sibyll(row, kappa=1.0):
    """Sibyll 2.3d from Fig. 16; systematic shifts borrowed from EPOS-LHC's conversion (Amendment 2)."""
    lgE = row[0]
    mu, V = SIB[lgE]
    E = 10 ** lgE * ESHIFT
    lgE_, X, Xs, Xu, Xd, S, Ss, Su, Sd = row
    ep = PAR4["EPOS-LHC"]
    mu0, V0, _ = convert(ep, lgE_, X, S)
    shifts = []
    for x, s in ((X + Xu, S + Su), (X + Xu, S - Sd), (X - Xd, S + Su), (X - Xd, S - Sd)):
        m1, v1, _ = convert(ep, lgE_, x, s)
        shifts.append((m1 - mu0, v1 - V0))
    nom = margins(mu, V, E, kappa)
    dmu = margins(mu + SIB_READ[0], V, E, kappa)
    dV = margins(mu, V + SIB_READ[1], E, kappa)
    corners = [margins(mu + a, V + b, E, kappa) for a, b in shifts]
    res = {}
    for k, m in nom.items():
        st = math.hypot(dmu[k] - m, dV[k] - m)
        sy = max(0.0, max(c[k] for c in corners) - m)
        tot = math.hypot(st, sy)
        res[k] = (m, (-m / tot) if (m < 0 and tot > 0) else 0.0)
    return res


def verdict(par_set, kappa=1.0, conv_shift=1.0, verbose=False):
    refuted = {"P2'": [], "P2": []}
    table = []
    for row in T4:
        lgE = row[0]
        if 10 ** lgE * ESHIFT <= 3e18:
            continue
        per_model = {name: evaluate(par, row, kappa, conv_shift) for name, par in par_set.items()}
        if lgE in SIB:
            per_model["Sibyll2.3d"] = evaluate_sibyll(row, kappa)
        for bridge in ("P2'", "P2"):
            keys = [k for k in per_model["EPOS-LHC"] if k.startswith(bridge + " ")]
            for k in keys:
                if lgE in SIB and all(per_model[mname].get(k, (0, 0))[1] > 3.0 for mname in per_model):
                    refuted[bridge].append((lgE, k))
        table.append((lgE, per_model))
    return refuted, table


def main():
    print("S1 comparison with composition data, both bridges.  Prereg: preregs/S1_comparison_prereg.md (+ Amendments 1, 2)")
    print(f"ceilings at E x {ESHIFT};  P2' per-nucleon ceiling {EC_NUCLEON:.4e} eV;  P2 iron ceiling {P2_CEIL[56]:.4e} eV\n")

    # ---------------------------------------------------------- C3: the conversion against Fig. 16
    print("=" * 104)
    print("C3  control: converted <lnA> (EPOS-LHC, QGSJetII-04; parameter set [4]) vs the paper's Fig. 16, |diff| <= 0.25")
    print("=" * 104)
    c3 = True
    for name in ("EPOS-LHC", "QGSJetII-04"):
        line = []
        for row in T4:
            if row[0] in FIG16[name]:
                mu, V, _ = convert(PAR4[name], row[0], row[1], row[5])
                d = mu - FIG16[name][row[0]]
                c3 &= abs(d) <= 0.25
                line.append(f"{row[0]:.2f}: {mu:.2f} vs {FIG16[name][row[0]]:.2f}")
        print(f"  {name:12s} " + " | ".join(line))
    mu, V, _ = convert(PAR4["QGSJetII-04"], 19.45, 775.3, 27.3)
    print(f"  QGSJetII-04 s2(lnA) at 19.45: {V:.2f} (Fig. 16: about -1.2)")
    print(f"  C3: {'PASS' if c3 else 'FAIL'}\n")
    if not c3:
        print("C3 failed: the conversion does not reproduce the paper. Stopping, as registered.")
        return

    # ---------------------------------------------------------- the moments
    print("=" * 104)
    print("The moments per bin: <lnA>, s2(lnA) (EPOS-LHC, QGSJetII-04 converted; Sibyll 2.3d read off Fig. 16)")
    print("=" * 104)
    print(f"  {'lgE':>5s} {'E x0.86':>9s} | {'EPOS <lnA>':>10s} {'s2':>6s} {'sig_p':>6s} | {'QGS <lnA>':>9s} {'s2':>6s} | "
          f"{'Sib <lnA>':>9s} {'s2':>6s} | {'lnA_min P2p':>11s} {'A_L (P2)':>8s}")
    for row in T4:
        lgE = row[0]
        E = 10 ** lgE * ESHIFT
        me, ve, sp = convert(PAR4["EPOS-LHC"], lgE, row[1], row[5])
        mq, vq, _ = convert(PAR4["QGSJetII-04"], lgE, row[1], row[5])
        sib = SIB.get(lgE)
        sibs = f"{sib[0]:9.2f} {sib[1]:6.2f}" if sib else f"{'-':>9s} {'-':>6s}"
        AL = AL_P2(E)
        print(f"  {lgE:5.2f} {E:9.2e} | {me:10.2f} {ve:6.2f} {sp:6.1f} | {mq:9.2f} {vq:6.2f} | {sibs} | "
              f"{lnAmin_P2p(E):11.2f} {('p only' if AL is None else str(AL)):>8s}")
    print("  sig_p = proton shower-to-shower width (g/cm^2) at that energy, EPOS-LHC; the measured sigma(Xmax) is in Table IV.\n")

    # ---------------------------------------------------------- the conditions
    refuted, table = verdict(PAR4)
    print("=" * 104)
    print("The conditions: violation in sigma (0 = satisfied), per model.  '*' = violated (> 3 sigma) under every model.")
    print("=" * 104)
    for bridge, keys in (("P2'", ["P2' (a)", "P2' (b)"]), ("P2", ["P2 (c)", "P2 (d)", "P2 (e)"])):
        print(f"  {bridge}")
        for lgE, pm in table:
            cells = []
            for k in keys:
                if k not in pm["EPOS-LHC"]:
                    continue
                vals = [pm[m][k][1] if k in pm[m] else float('nan') for m in pm]
                star = "*" if (lgE, k) in refuted[bridge] else " "
                cells.append(f"{k.split()[1]} " + "/".join(f"{v:4.1f}" for v in vals) + star)
            print(f"    {lgE:5.2f}  [{'/'.join(m[:4] for m in pm)}]  " + "   ".join(cells))
    print()

    # ---------------------------------------------------------- verdicts + kappa
    print("=" * 104)
    print("VERDICT (registered rule; parameter set [4])")
    print("=" * 104)
    for bridge in ("P2'", "P2"):
        r = refuted[bridge]
        if r:
            print(f"  {bridge}: REFUTED -- violated under every model in {len(r)} bin-condition(s): "
                  + ", ".join(f"{lgE:.2f} {k.split()[1]}" for lgE, k in r))
            for kappa in np.logspace(0, 4, 161):
                if not verdict(PAR4, kappa)[0][bridge]:
                    print(f"        kappa needed to remove every refutation: {kappa:.0f} "
                          f"(ceilings x {kappa ** 0.25:.2f}); kappa's stated range is 1/2pi .. 2pi")
                    break
            else:
                print("        no kappa up to 1e4 removes it")
        else:
            print(f"  {bridge}: survives this test (which confirms nothing)")
    print()

    # ---------------------------------------------------------- checks, printed not gated
    print("=" * 104)
    print("Checks (printed, not gated)")
    print("=" * 104)
    r5 = verdict(PAR5)[0]
    print(f"  parameter set [5]:            P2' {'REFUTED' if r5[chr(80)+'2'+chr(39)] else 'survives'}   P2 {'REFUTED' if r5['P2'] else 'survives'}")
    rc = verdict(PAR4, conv_shift=ESHIFT)[0]
    print(f"  conversion at lowered energy: P2' {'REFUTED' if rc[chr(80)+'2'+chr(39)] else 'survives'}   P2 {'REFUTED' if rc['P2'] else 'survives'}")
    # P2 with nuclei heavier than iron allowed (support {0} u [ln57, ln238]) in the top bins
    print("  P2 with nuclei heavier than iron allowed above iron's ceiling (gap (0, ln 57)):")
    for row in T4[-3:]:
        for name, par in PAR4.items():
            mu, V, _ = convert(par, row[0], row[1], row[5])
            need = mu * (math.log(57) - mu) if mu < math.log(57) else 0.0
            print(f"    {row[0]:.2f} {name:12s} <lnA> {mu:.2f}: needs s2 >= {need:.2f}, has {V:.2f}")
    print("  Telescope Array (secondary): not obtained in this run; its reading of the top as light stands as stated.")


if __name__ == "__main__":
    main()
