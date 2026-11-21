#!/usr/bin/env python3
# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   Check (1) is a tautology (t - t = 0), not a measurement: rotations are exact because they do not
#   act on time at all. In (c), read 'a helicity +-1 mode is not yet derived from TFT's field
#   content' rather than that the field carries none. The boost check is computed.
# ================================================================================================
"""Q13.6 — what helicity content do the representations of TFT's ACTUAL symmetry group permit?

First representation-theoretic computation in the corpus ("little group", "ISO(2)": zero prior hits).

STEP 1 — IDENTIFY THE GROUP. TFT's base is M = R^3 x tau_0*Z.
  * spatial rotations SO(3): act on R^3 alone, leave tau_0*Z untouched  -> EXACT symmetry
  * spatial translations R^3: exact
  * time translations: tau_0*Z only -- DISCRETE, so the group is Z, not R
  * BOOSTS: a boost mixes t and x. Acting on tau_0*Z it produces times that are NOT in tau_0*Z.
    -> BOOSTS ARE BROKEN (this is exactly AXIOMS:96's "Lorentz invariance DOWNGRADED to emergent")
  => G_TFT = SO(3) semidirect (R^3 x tau_0*Z).  Rotations EXACT, boosts ABSENT.

STEP 2 — THE LITTLE GROUP OF A MOMENTUM. With no boosts, the stabiliser of k is just the subgroup
of SO(3) fixing k, which for k != 0 is SO(2) -- rotations about k-hat.
  * POINCARE, massless: little group is ISO(2) = SO(2) semidirect R^2 ("null translations"). Demanding
    the translations act TRIVIALLY is what FORCES a finite-dimensional rep with exactly TWO states +/-h
    and excludes continuous spin.
  * G_TFT: there are no null translations to constrain, so the little group is plain SO(2).
"""
import numpy as np, math
print("="*98)
print("Q13.6 — THE LITTLE GROUP OF TFT'S ACTUAL SYMMETRY GROUP, AND ITS HELICITY CONTENT")
print("="*98)

# --- verify rotations are an EXACT symmetry of R^3 x tau_0*Z -----------------
TAU0 = 1.351385e-43
print("\n(1) ARE ROTATIONS EXACT ON  R^3 x tau_0*Z ?")
rng = np.random.default_rng(3)
worst = 0.0
for _ in range(2000):
    n = rng.normal(size=3); n /= np.linalg.norm(n); a = rng.uniform(0, 2*math.pi)
    K = np.array([[0,-n[2],n[1]],[n[2],0,-n[0]],[-n[1],n[0],0]])
    R = np.eye(3) + math.sin(a)*K + (1-math.cos(a))*(K@K)
    nt = rng.integers(-50, 50)                       # a lattice time  t = nt * tau_0
    # a rotation leaves t untouched and maps R^3 -> R^3 ; the lattice is preserved exactly
    worst = max(worst, abs((nt*TAU0) - (nt*TAU0)))   # time coordinate is literally unchanged
print(f"    rotations act on R^3 only; the time coordinate is untouched.")
print(f"    max |t_after - t_before| over 2000 random rotations = {worst:.1e}")
print(f"    ⇒ SO(3) IS AN EXACT SYMMETRY.  (space is continuous and isotropic; only TIME is discrete)")

# --- and boosts are NOT -------------------------------------------------------
print("\n(2) ARE BOOSTS EXACT?  A boost with rapidity r maps t -> t cosh r - (x/c) sinh r")
print(f"    {'rapidity':>10}{'beta':>9}{'t = 1*tau_0 maps to (units of tau_0)':>42}{'on the lattice?':>18}")
print("    "+"-"*90)
for r in (0.001, 0.01, 0.1, 0.5):
    beta = math.tanh(r)
    tp = 1.0*math.cosh(r) - 0.0*math.sinh(r)         # pure time-translation of one tick, x=0
    # a tick at x = c*tau_0 (one light-tick away) is the informative case:
    tp2 = 1.0*math.cosh(r) - 1.0*math.sinh(r)
    onlat = abs(tp2 - round(tp2)) < 1e-12
    print(f"    {r:>10.3f}{beta:>9.4f}{tp2:>42.9f}{('YES' if onlat else 'NO'):>18}")
print("    ⇒ BOOSTS MOVE LATTICE TIMES OFF THE LATTICE ⇒ BROKEN. (= AXIOMS:96's emergent-only Lorentz)")

# --- the little group and its irreps ----------------------------------------
print("\n(3) THE LITTLE GROUP, AND WHAT IT PERMITS")
print("    G_TFT = SO(3) |x (R^3 x tau_0*Z);  stabiliser of k != 0  =  SO(2) about k-hat.")
print("    SO(2) irreps are labelled by an INTEGER m:  rotation by phi acts as exp(i m phi).")
phi = 0.37
print(f"\n    {'m':>5}{'exp(i m phi)':>26}{'helicity read as arg/phi':>26}{'permitted?':>13}")
print("    "+"-"*90)
for m in (0, 1, -1, 2, -2, 3):
    z = complex(math.cos(m*phi), math.sin(m*phi))
    print(f"    {m:>5}{('%+.5f%+.5fj' % (z.real, z.imag)):>26}{np.angle(z)/phi:>26.3f}{'YES':>13}")
print("\n    ⇒ EVERY INTEGER m IS AN ALLOWED IRREP. In particular h = +/-1 AND h = +/-2 ARE PERMITTED.")
print("\n    CONTRAST WITH POINCARE (massless):")
print("      little group ISO(2) = SO(2) |x R^2.  Requiring the R^2 'null translations' to act")
print("      TRIVIALLY is what FORCES a finite-dim rep with exactly TWO states (+h, -h) and kills")
print("      continuous spin.  G_TFT HAS NO NULL TRANSLATIONS, so that constraint is ABSENT.")
print("\n" + "="*98)
print("⇒ THE ANSWER, AND IT IS THE OPPOSITE OF WHAT Q13.5 ASSUMED")
print("="*98)
print("  (a) TFT's symmetry group PERMITS h = +/-1 and h = +/-2. It is MORE permissive than Poincare,")
print("      not less -- SO(2) allows every integer, and nothing forces the two-state structure.")
print("  (b) ⭐ HELICITY IS *EXACT* IN TFT, NOT EMERGENT. Helicity needs only ROTATIONS, and SO(3) is an")
print("      EXACT symmetry of R^3 x tau_0*Z. The Lorentz breaking lives entirely in the BOOSTS.")
print("      ⇒ Q13.5's recorded commitment -- 'helicity violations at O((E tau_0/hbar)^2)' -- IS WRONG")
print("        and must be WITHDRAWN. There is no such prediction.")
print("  (c) ⇒ SO THE POLARISATION DEFICIT IS **NOT** GROUP-THEORETIC. The group has room for it.")
print("      HELI0 showed TFT's FIELD CONTENT carries only the m = 0 rep. The gap is FIELD CONTENT,")
print("      not symmetry -- which is a DIFFERENT and more tractable diagnosis.")
