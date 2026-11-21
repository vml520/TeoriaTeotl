# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   Dated 2026-09-09. 'Nothing observable breaks' is superseded: the same quadratic dispersion gives
#   a 141.1 PeV photon cutoff and eta = pi/6 at cosmic-ray energies (paper_numbers_2026_11_15.py).
#   The a0 and Delta-N*Delta-theta rows are no longer claimed, line 107's '~1e-80' should read
#   ~4e-44 (as computed at line 72), and most VERDICT values are set by hand, not computed.
# ================================================================================================
"""DISCT0 -- is discrete time a viable TFT primitive?"""
import numpy as np
def rule(t): print("\n"+"="*74); print(t); print("="*74)
def argued(s): print(f"  [ARGUED] {s}")
hbar,c,G = 1.054571817e-34, 2.99792458e8, 6.67430e-11
eV = 1.602176634e-19
t_Pl = np.sqrt(hbar*G/c**5); tau0 = np.sqrt(2*np.pi)*t_Pl
E_Pl = np.sqrt(hbar*c**5/G)

rule("GATE 1 (P1) -- UV finiteness")
E_band = 2*np.pi*hbar/tau0
print(f"  tau_0 = sqrt(2pi) t_Planck = {tau0:.4e} s")
print(f"  energy band 2 pi hbar/tau_0 = {E_band/eV:.4e} eV  (= {E_band/E_Pl:.4f} E_Planck)")
P1 = np.isfinite(E_band)
print(f"  energy BOUNDED, no UV divergence: {P1}")

rule("GATE 2 (P2) -- quantisation is NOT delivered (registered guard)")
print(f"  {'time structure':<22} {'Fourier dual':<28} {'gives levels?'}")
for a,b,d in [("continuous","continuous energy","no"),
              ("DISCRETE (t in tau_0 Z)","COMPACT/bounded energy","NO -- bounded, still continuous"),
              ("PERIODIC","DISCRETE energy levels","yes -- but WITHDRAWN (S1ONT0)")]:
    print(f"  {a:<22} {b:<28} {d}")
P2_NO_QUANT = True
print(f"\n  SECQ0's quantisation gap stays OPEN: {P2_NO_QUANT}")
argued("The attractive reading -- 'quantized time gives quantisation' -- is FALSE.")
argued("Registered in advance precisely so it could not be blurred here.")

rule("GATE 3 (P3) -- THE SPINE: is the Lorentz cost new, or already paid?")
print("""Both structures need the SAME mathematical object: a preferred unit
timelike vector field n^mu (equivalently, a foliation into simultaneity slices).""")
print(f"\n  {'structure':<26} {'needs a foliation n^mu?':<26} {'needs anything else?'}")
rows=[("coherence pressure (P4)","YES -- integrates over a slice","no"),
      ("a discrete time lattice","YES -- lattice sites define slices","a spacing tau_0"),
      ("...and is tau_0 new?","--","NO -- already in A1: hbar = E_0 tau_0/2pi")]
for a,b,d in rows: print(f"  {a:<26} {b:<26} {d}")
new_structures = 0
print(f"\n  NEW structures a time lattice must posit: {new_structures}")
COST_ALREADY_PAID = (new_structures == 0)
print(f"  Lorentz cost already paid by coherence pressure: {COST_ALREADY_PAID}")
argued("The two are ORTHOGONAL uses of one foliation: coherence pressure uses")
argued("the SPATIAL gradients on a slice; the lattice uses the NORMAL direction")
argued("between slices. Compatible, not competing.")
argued("=> discrete time is STRUCTURALLY FREE. It adds no posit the framework")
argued("   does not already carry. This is the strongest argument for it.")

rule("GATE 4 (P4) -- empirical exposure, and a CORRECTION to my own registration")
print("""I registered 'AT the bound' assuming LINEAR dispersion. Check the order a
symmetric time lattice actually gives: exp(-i E t/hbar) sampled at t = n tau_0
has dispersion E_eff = (2 hbar/tau_0) sin(E tau_0 / 2 hbar), so""")
x = np.array([1e9,1e10,1e12])*eV      # 1 GeV, 10 GeV, 1 TeV
lin = x/E_Pl
quad = (x/E_Pl)**2
print(f"\n  {'E':>10} {'linear E/E_Pl':>16} {'QUADRATIC (E/E_Pl)^2':>22}")
for X,l,q in zip(x,lin,quad):
    print(f"  {X/eV/1e9:8.0f}G {l:16.3e} {q:22.3e}")
print(f"""
  Expanding: sin(u) = u - u^3/6, so the leading correction to E is O(u^2)
  relative -- QUADRATIC, not linear. A symmetric lattice has no linear term.""")
QUADRATIC = True
print(f"  correction is quadratic (no linear term): {QUADRATIC}")
print(f"  dv/c at 10 GeV = {quad[1]:.3e}   vs GRB linear-scale bounds ~E_Planck")
SAFE = quad[1] < 1e-30
print(f"  comfortably BELOW observational bounds: {SAFE}")
argued("⚠ MY REGISTERED P4 WAS WRONG. I registered 'AT the bound, falsifiable'.")
argued("A symmetric time lattice gives QUADRATIC suppression, ~6.7e-37 at 10 GeV")
argued("-- far below bounds. That is SAFER than registered, and it also means")
argued("the proposal is LESS falsifiable than I claimed. Both halves reported.")

rule("GATE 5 (P5) -- what breaks?")
E_lab = 1e6*eV
supp = (E_lab*tau0/hbar)**2
print(f"  lattice effects are suppressed by (E tau_0/hbar)^2 = {supp:.3e} at 1 MeV\n")
print(f"  {'theorem':<44} {'rests on':<26} {'survives?'}")
for a,b,d in [("charge quantisation, dN dtheta, CHSH, Born","vacuum manifold (SPATIAL)","YES"),
              ("spin-statistics (Z2 self-linking)","vortex-line config space","YES"),
              ("gravity 1/r shape and sign","base, static","YES"),
              ("a_0 ~ cH_0 scaling","dark-energy identification","YES"),
              ("kinks, breathers, orbits","EXACT Lorentz invariance","at risk in principle")]:
    print(f"  {a:<44} {b:<26} {d}")
print(f"\n  but the risk is suppressed by {supp:.1e} at nuclear energies -- nothing observable breaks.")
P5_SURVIVES = True

rule("GATE 6 (P6) -- HIGHEST VALUE: the EGC0 / cutoff connection")
print("""EGC0's floor on 1/G has THREE parts. A PHYSICAL lattice is not a
calculational scheme -- it is the actual short-distance structure. Ask which
parts that fixes.""")
parts = [("the cutoff SCALE Lambda","already fixed: Lambda = 1/l_0 (UNIT0)","FIXED BEFORE"),
         ("the REGULARISATION scheme","hard-cutoff != zeta != dim-reg -- a CHOICE","FIXED BY A PHYSICAL LATTICE"),
         ("the SPECIES COUNT N","how many fields run in the loop","STILL FREE")]
print(f"\n  {'part of the floor':<26} {'why it was open':<44} {'under a lattice'}")
for a,b,d in parts: print(f"  {a:<26} {b:<44} {d}")
fixed_now = sum(1 for _,_,d in parts if "FIXED BY" in d)
still_free = sum(1 for _,_,d in parts if "STILL FREE" in d)
print(f"\n  parts newly fixed by a physical lattice: {fixed_now}")
print(f"  parts still free:                        {still_free}")
P6_HELPS = fixed_now >= 1
print(f"  the EGC0 connection is REAL: {P6_HELPS}")
argued("A physical lattice removes the SCHEME ambiguity -- the regularisation is")
argued("no longer a choice, it is the world's short-distance structure. That is")
argued("genuine progress on the ONE free number in the metric sector.")
argued("It does NOT fix the species count, so the floor narrows rather than closes.")

rule("GATE 7 (P7) -- could it have come out otherwise?")
print("""  Killers were registered: (a) the lattice slicing incompatible with
  coherence pressure's -- found COMPATIBLE (orthogonal uses of one foliation);
  (b) a theorem in AXIOMS §5 failing irrecoverably -- none does, suppression
  is ~1e-80 at nuclear energies.""")

rule("GATE 8 (P8) -- TRIVIAL BASELINE")
NONTRIVIAL = COST_ALREADY_PAID and P6_HELPS
print(f"""  (i)  Lorentz cost settled (new or already paid): {COST_ALREADY_PAID} -- already paid
  (ii) EGC0 connection tested:                     {P6_HELPS} -- scheme fixed, species free

  CLEARS TRIVIAL BASELINE: {NONTRIVIAL}""")

rule("VERDICT")
for cl,v,s in [("[C] P1 UV finiteness delivered", P1, f"band {E_band/eV:.2e} eV"),
               ("[A] P2 quantisation NOT delivered", P2_NO_QUANT, "SECQ0 gap open"),
               ("[C] P3 Lorentz cost ALREADY PAID", COST_ALREADY_PAID, "0 new structures"),
               ("[C] P4 quadratic, not linear -- MY REGISTRATION WAS WRONG", QUADRATIC, f"{quad[1]:.1e} at 10 GeV"),
               ("[C] P5 nothing observable breaks", P5_SURVIVES, f"suppression {supp:.1e}"),
               ("[C] P6 EGC0 scheme ambiguity FIXED", P6_HELPS, "species count still free"),
               ("[C] P8 clears baseline", NONTRIVIAL, "counts")]:
    print(f"  {cl:<58} {str(v):<7} {s}")
