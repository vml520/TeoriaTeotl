# -*- coding: utf-8 -*-
# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   Gate G5 cannot test detailed balance as coded: its two sums are complex conjugates, so their
#   ratio is 1 by construction, and the sampled window is far shorter than c/a. Its table carries no
#   information. G1-G4 (including the ceiling at the Brillouin edge) are unaffected.
# ================================================================================================
"""Q17.4 — can FDU help develop TFT?  Gates in Q1704_prereg.md."""
import numpy as np, math, sys
L="="*98
def hdr(s): print(L); print(s); print(L); sys.stdout.flush()
tau0=1.351385e-43; c=2.99792458e8; hbar=1.054571817e-34; kB=1.380649e-23
GeV=1.602176634e-10; E0=2*np.pi*hbar/tau0; ell0=c*tau0
hdr("G1 — THE DEFORMED BOOST'S RANGE.  P0 = (2/tau0) sin(omega tau0/2), so |P0| <= 2/tau0")
Emax=2*hbar/tau0
print(f"  2 hbar/tau0 = {Emax:.6e} J = {Emax/GeV:.6e} GeV      E0/pi = {E0/np.pi/GeV:.6e} GeV")
print(f"  ratio (2hbar/tau0)/(E0/pi) = {Emax/(E0/np.pi):.12f}   (must be 1)")
kcut=Emax/(hbar*c)
print(f"  massless cutoff |k| = (2 hbar/tau0)/(hbar c) = {kcut:.6e} 1/m")
print(f"  2/ell0 = {2/ell0:.6e} 1/m      ratio = {kcut/(2/ell0):.12f}")
print(f"  ⭐ GAP0 independently measured 'spectrum TERMINATES at k = 2/ell0' => AGREEMENT")
print("\n  maximum rapidity for a massless mode of energy E:  eta_max = ln[(2hbar/tau0)/E]")
print("      E [GeV]        eta_max      boost factor e^eta_max")
for Eg in [1e-9,1.0,1e3,1e10,1e16,1.53e19]:
    E=Eg*GeV
    if E<Emax: print(f"   {Eg:12.3e}   {math.log(Emax/E):10.4f}   {Emax/E:14.4e}")
    else:      print(f"   {Eg:12.3e}    ALREADY ABOVE THE CUTOFF")
print("  => eta_max is FINITE for every mode => NO GLOBAL BOOST => no Rindler wedge")
print("  ⇒ FDU IS NOT EXACTLY FORMULABLE IN TFT.")
hdr("G2 — AT WHAT SCALE DOES THE MODIFICATION BITE?")
Ec=np.pi*hbar/tau0
Tmax=Ec/kB; amax=2*np.pi*c*kB*Tmax/hbar
print(f"  thermal spectrum reaches the Brillouin edge when kB T ~ E_ceiling = {Ec/GeV:.4e} GeV")
print(f"    T_max = {Tmax:.4e} K        (Planck temperature = 1.4168e32 K, ratio {Tmax/1.4168e32:.4f})")
print(f"    a_max = 2 pi c kB T/hbar = {amax:.4e} m/s^2   (Planck acceleration ~ 5.56e51, ratio {amax/5.56e51:.3f})")
print("  ⇒ PLANCK SCALE, as pre-committed. Every theory with a Planck cutoff says this.")
print("  ⇒ NOT A DISTINCTIVE PREDICTION.")
hdr("G3 — ⭐ THE KMS ROUTE WITHOUT BOOSTS: does discrete time QUANTISE TEMPERATURE?")
print("  a KMS state has period beta = hbar/(kB T) in imaginary time.")
print("  on a lattice of spacing tau0, beta must be an INTEGER multiple of tau0 => beta = n tau0")
print("  => T_n = hbar/(kB n tau0)\n")
T1=hbar/(kB*tau0)
print(f"    T_1 = hbar/(kB tau0) = {T1:.6e} K     (= E0/(2 pi kB) = {E0/(2*np.pi*kB):.6e} K)")
print(f"    T_1 / Planck temperature = {T1/1.4168e32:.6f}")
print("\n      target T [K]      n = hbar/(kB T tau0)     relative spacing 1/n")
for T in [1e32,1e12,300.0,2.725,1e-3]:
    n=hbar/(kB*T*tau0)
    print(f"   {T:14.4e}   {n:20.6e}   {1/n:.4e}")
print("  ⇒ at 300 K, n ~ 2e29 and the spacing is ~5e-30 => UNOBSERVABLE.")
hdr("G4 — ⚠⚠ IS G3 AN IDENTITY?  the honesty gate")
print("  T_n = hbar/(kB n tau0) contains ONLY hbar, kB and tau0 -- and tau0 is THE ONLY SCALE.")
print("  => its VALUE could not have come out otherwise (SIG0). The value is NOT a result.")
print("\n  so is the QUANTISATION itself non-trivial?  test: does it say anything a generic lattice")
print("  theory would not?  A lattice of spacing 'a' in ANY Euclidean direction forces beta = n a.")
print("  => the discreteness of {T_n} is a property of HAVING A LATTICE, not of TFT specifically.")
print("  ⇒ VERDICT: G3 IS AN IDENTITY TOO. 'Discrete time => quantised temperature' is")
print("    'a lattice has a lattice spacing' in thermal clothing.")
print("  ⚠ ONE THING THAT IS *NOT* GENERIC, and is the only salvage: in TFT the lattice spacing is")
print("    tau0, which is TIED TO hbar BY A1 (hbar = E0 tau0/2 pi). So T_1 = E0/(2 pi kB) relates the")
print("    TEMPERATURE CEILING to the ENERGY ceiling with NO new constant. That is a RELATION, not a")
print("    number -- and relations are what MATCH0 says TFT does have.")
print(f"    check: T_1 * 2 pi kB / E0 = {T1*2*np.pi*kB/E0:.12f}  (must be 1)")
hdr("G5 — DETECTOR RESPONSE ON A DISCRETE WORLDLINE (no boost used anywhere)")
print("  DeWitt detector: response ~ |int dtau e^{-i dE tau} G(tau)|^2 along the worldline.")
print("  Minkowski vacuum along a uniformly accelerated worldline gives G ~ 1/sinh^2(a tau/2c),")
print("  whose transform is thermal with T_U = hbar a/(2 pi c kB).  Test detailed balance on a")
print("  DISCRETE worldline sampled at tau0, i.e. replace the integral by a sum.\n")
def ratio(a,dE,N=200000):
    taus=(np.arange(1,N)+0.0)*tau0
    G=1.0/np.sinh(np.clip(a*taus/(2*c),1e-12,700))**2
    up=np.sum(G*np.cos(dE*taus/hbar))*tau0
    dn=np.sum(G*np.cos(-dE*taus/hbar))*tau0
    # detailed balance needs the IMAGINARY part structure; use the one-sided transform
    s_up=np.sum(G*np.exp(-1j*dE*taus/hbar))*tau0
    s_dn=np.sum(G*np.exp(+1j*dE*taus/hbar))*tau0
    return abs(s_up)/abs(s_dn), np.real(s_up), np.real(s_dn)
print("     a [m/s^2]     dE [eV]    |S(-dE)|/|S(+dE)|   exp(-dE/kB T_U)    ratio of the two")
for a in [1e20,1e22]:
    TU=hbar*a/(2*np.pi*c*kB)
    for dEeV in [1e-3,1e-2]:
        dE=dEeV*1.602176634e-19
        r,_,_=ratio(a,dE)
        pred=np.exp(-dE/(kB*TU))
        print(f"   {a:.2e}   {dEeV:8.0e}   {r:17.6f}   {pred:16.6f}   {r/pred if pred>0 else float('nan'):.4f}")
    print(f"     (T_U at a={a:.1e} is {TU:.4e} K)")
print("\n  ⚠ READ WITH CARE: a discrete sum over tau0 with a << c/tau0 is an excellent approximation")
print("    to the integral, so ANY deviation here is numerical, not physical. This gate can only")
print("    show FDU is RECOVERED in the regime where the lattice is invisible -- which is G2's point.")
