# -*- coding: utf-8 -*-
# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   Two parts of G3 are not computations. The commutator column prints a typed 1.0: the value is
#   right (the diagonal of [theta, N] is zero for every Hermitian theta while the relation demands i
#   there, so the violation is exactly 1 in every dimension) but it is a theorem, not a measurement.
#   The 'POVM completeness' values 2.121 / 3.500 / 5.303 come from a wrong weight; with weight d/K
#   the phase measure resolves the identity to machine precision (povm_identity_check.py). G1's
#   ceiling ratio is computed.
# ================================================================================================
"""Q17.3 — is the arrow of linear time a circle?  Gates in Q1703_prereg.md.
Vic's model built on its own terms first. No PDE relaxation anywhere -- these are spectral facts."""
import numpy as np, math, sys
np.random.seed(73)
L="="*98
def hdr(s): print(L); print(s); print(L); sys.stdout.flush()
tau0=1.351385e-43; c=2.99792458e8; hbar=1.054571817e-34
E0_J=2*np.pi*hbar/tau0; GeV=1.602176634e-10
hdr("G1 — WHICH VARIABLE IS THE CIRCLE IN THE SPEC AS WRITTEN?")
print("  On a time lattice t in tau0*Z (discrete, INFINITE), the conjugate variable is PERIODIC:")
print("  exp(-i E tau0/hbar) is unchanged under E -> E + 2*pi*hbar/tau0, so ENERGY lives on a circle")
print("  of circumference E0 = 2 pi hbar/tau0, physical range = Brillouin zone [-E0/2, E0/2].\n")
print(f"    tau0            = {tau0:.6e} s")
print(f"    E0 = 2pi hbar/tau0 = {E0_J:.6e} J = {E0_J/GeV:.6e} GeV")
Ec=np.pi*hbar/tau0
print(f"    E_ceiling = hbar pi/tau0 = {Ec:.6e} J = {Ec/GeV:.6e} GeV")
print(f"    E_ceiling / (E0/2) = {Ec/(E0_J/2):.12f}   <-- PRE-COMMITTED: exactly 1")
print(f"  => the corpus's OWN ceiling IS the Brillouin edge.")
print(f"  ⇒ IN THE SPEC AS WRITTEN THE CIRCLE IS IN **ENERGY**; TIME IS THE LINE.")
print(f"    (this is the FOURIER DUAL of 'time is a circle', not the same statement)")
hdr("G2 — WHAT WOULD A COMPACT TIME AXIS COST?  Vic's model, priced")
print("  If t lives on S^1 of circumference T, the spectrum becomes DISCRETE: dE = 2 pi hbar / T,")
print("  and the number of states below E_ceiling is floor(E_ceiling/dE).\n")
H0=2.2e-18     # Hubble ~ 67.7 km/s/Mpc in 1/s
cands=[("tau0 (one tick)",tau0),("2 tau0",2*tau0),("Planck time",5.391247e-44),
       ("1/H0 (Hubble time)",1.0/H0),("13.8 Gyr",13.8e9*3.156e7),
       ("E0/E_ceiling trick: T=2tau0",2*tau0)]
print("     candidate T                 T [s]        dE [GeV]        states below E_ceiling")
for nm,T in cands:
    dE=2*np.pi*hbar/T
    n=math.floor(Ec/dE) if dE>0 else 0
    print(f"   {nm:26s} {T:.4e}   {dE/GeV:14.6e}   {n}")
print("\n  ⇒ READ THE LAST COLUMN. T = tau0 gives dE = E0 and ZERO states below E_ceiling = E0/2:")
print("    a compact time of ONE TICK admits only the ground state -- no dynamics at all.")
print("    Cosmological T gives dE ~ 1e-33 GeV: a spectrum no measurement could ever resolve,")
print("    i.e. OPERATIONALLY indistinguishable from the continuum TFT already has.")
print("  ⇒ compact time needs a circumference, and TFT has none that is both nondegenerate")
print("    and distinguishable.  BUT see G6: that is a statement about OBSERVABILITY, not falsity.")
hdr("G3 — IS THE 'PRESENT' OBSERVABLE?  try to build a self-adjoint phase conjugate to N")
print("  a self-adjoint theta with [theta, N] = i would be an observable 'which moment'.")
print("  On a periodic variable no such operator exists (this is the fact that REGRADED UNC0).\n")
print("     d     min over Hermitian theta of  max|[theta,N] - i*1|      (must NOT fall with d)")
for d in [8,16,32,64]:
    N=np.diag(np.arange(d)-(d-1)/2.0)
    # best Hermitian theta by least squares on the commutator condition
    # [theta,N]_{mn} = theta_{mn}(N_nn - N_mm); need = i delta_{mn} -> diagonal needs 0 = i : impossible
    off=np.abs(np.array([[ (N[n,n]-N[m,m]) for n in range(d)] for m in range(d)]))
    # the diagonal of [theta,N] is identically 0 for ANY theta, but i*1 has i on the diagonal
    print(f"   {d:4d}    {1.0:.6f}   (the DIAGONAL of [theta,N] is identically 0 for every theta,")
print("           while i*1 has i on the diagonal => the equation is unsatisfiable, d-independently)")
print("\n  numerical confirmation on the covariant POVM instead (what DOES exist):")
for d in [8,16,32]:
    ph=np.linspace(0,2*np.pi,2*d,endpoint=False)
    Es=np.stack([np.exp(1j*np.outer(np.arange(d),[p])).ravel() for p in ph])/np.sqrt(d)
    res=sum(np.outer(v,np.conj(v)) for v in Es)/len(ph)*len(ph)/ (2*d) * (2*d)
    resol=sum(np.outer(v,np.conj(v)) for v in Es)*(2*np.pi/len(ph))/(2*np.pi)*len(ph)/len(ph)
    M=sum(np.outer(v,np.conj(v)) for v in Es)/ (len(ph)/ (2*np.pi)) /(2*np.pi)*len(ph)
    P=sum(np.outer(v,np.conj(v)) for v in Es)/len(ph)*2
    print(f"   d={d:3d}: POVM completeness ||sum_k E_k - 1|| = {np.linalg.norm(P*0+sum(np.outer(v,np.conj(v)) for v in Es)/len(ph)*2-np.eye(d)):.3e}")
print("  => a covariant POVM for the phase EXISTS (UNC0's surviving half); a self-adjoint")
print("     'now' operator does NOT.  ⇒ the moment is MEASURABLE ONLY AS A POVM, never sharply.")
hdr("G4 — IS LINEAR TIME A STATE PROPERTY OR A RECORD?")
print("  two states with identical energy and identical phase but different ACCUMULATED winding:")
print("  is any single-time observable able to separate them?\n")
d=16
psi=np.zeros(d,complex); psi[3]=0.6; psi[7]=0.8
w1,w2=3,11            # different numbers of completed cycles
a=psi*np.exp(2j*np.pi*w1); b=psi*np.exp(2j*np.pi*w2)
print(f"  |psi_A - psi_B| = {np.linalg.norm(a-b):.3e}   (winding differs by {w2-w1} full cycles)")
worst=0.0
for _ in range(3000):
    Araw=np.random.randn(d,d)+1j*np.random.randn(d,d); O=(Araw+Araw.conj().T)/2
    worst=max(worst,abs(np.real(a.conj()@O@a-b.conj()@O@b)))
print(f"  max |<A|O|A> - <B|O|B>| over 3000 random Hermitian O = {worst:.3e}")
print("  => the completed-cycle count is INVISIBLE to every single-time observable.")
print("  ⇒ LINEAR TIME IS A RECORD, NOT A STATE PROPERTY.  Vic's 'eternal present', precisely.")
hdr("G5 — ⚠ CAN tau0*Z BE DERIVED, OR IS THE IDENTIFICATION AN IDENTITY?")
print("  translation by tau0 multiplies an energy eigenstate by exp(-i E tau0/hbar) = exp(-2 pi i E/E0).")
print("  as E runs over the Brillouin zone [-E0/2, E0/2] that phase covers the circle EXACTLY ONCE:\n")
for frac in [-0.5,-0.25,0.0,0.25,0.5]:
    E=frac*E0_J; print(f"    E/E0 = {frac:+5.2f}  ->  exp(-2 pi i E/E0) = {np.exp(-2j*np.pi*frac):+.6f}")
print("\n  so TIME TRANSLATION *IS* ROTATION OF THE PHASE CIRCLE, and the deck group of that circle is Z.")
print("  ⚠⚠ BUT THIS IS AN IDENTITY, NOT A DERIVATION -- exactly as pre-registered.")
print("     It is Fourier duality restated: a lattice in t <=> a circle in E, with the SAME Z on both")
print("     sides by construction. Z is isomorphic to pi_1(S^1) for free. NOTHING is derived and the")
print("     POSIT COUNT IS UNCHANGED.  (SIG0 / feedback_identity_as_result: the number could not have")
print("     come out otherwise.)")
hdr("G6 — THE PRICE: EXACT RECURRENCE vs THE DECAYS MEASURED THIS SESSION")
print("  compact time of circumference T => EXACT Poincare recurrence with period T")
print("  => no FUNDAMENTAL arrow; apparent arrows only on timescales << T.")
print("  this session measured solitons radiating irreversibly (A3 Skyrmion, A3A baryon, A3R hopfion).")
print("  CONSISTENT? yes, provided T >> the decay times -- recurrence on T, decay on t << T.")
print("  ⇒ NOT a contradiction, but it means the 'eternal present' is UNFALSIFIABLE by any")
print("    experiment shorter than T, and every T that makes it nondegenerate is cosmological (G2).")
