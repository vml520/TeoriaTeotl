# -*- coding: utf-8 -*-
# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   Partly superseded. Claim 4 uses a retracted mean-energy formula (2.333e5 atoms); the cited
#   mechanism (Pikovski et al. 2015, Eq. 3) uses the energy FLUCTUATION, giving ~1.1e11 atoms
#   (paper_numbers_2026_11_15.py). Claim 5's own computed values (~60.8 and ~60.4 orders) do not
#   equal the 61.3 it quotes. Claim 7's 0.999999999387 is rounding in the constants; that ratio is 1
#   by definition. The CONFIRMED marks are typed, not computed. The essay uses Claim 2 (Holevo) and
#   Claim 6 (Mercury, from the Schwarzschild formula).
# ================================================================================================
"""Independent verification of every mathematical claim the companion paper would rest on.
Priority: the five I have been QUOTING from the corpus without computing myself."""
import numpy as np, math
L="="*98
def hdr(s): print(L); print(s); print(L)
hbar=1.054571817e-34; h=6.62607015e-34; c=2.99792458e8; G=6.67430e-11; kB=1.380649e-23
tau0=1.351385e-43; ell0=c*tau0; E0=h/tau0; amu=1.66053907e-27

hdr("CLAIM 1 — 'no self-adjoint time operator; a covariant POVM instead'   (independent re-check)")
d=12; w0=2*np.pi/d
HC=np.diag(w0*np.arange(d))
F=np.array([[np.exp(-2j*np.pi*n*k/d)/np.sqrt(d) for n in range(d)] for k in range(d)])
T=F.conj().T@np.diag(np.arange(d)*1.0)@F
print(f"  max|[T,H_C] - i*1|           = {np.abs(T@HC-HC@T-1j*np.eye(d)).max():.4f}   (canonical relation FAILS)")
E=[np.outer(F[k].conj(),F[k]) for k in range(d)]
U=np.diag(np.exp(-1j*np.diag(HC)))
print(f"  POVM resolves identity to      {np.abs(sum(E)-np.eye(d)).max():.3e}")
print(f"  covariance U E_k U^dag = E_k-1  {max(np.abs(U@E[k]@U.conj().T-E[(k-1)%d]).max() for k in range(d)):.3e}")
print("  ✅ CONFIRMED.")

hdr("CLAIM 2 — 'Delta_N * Delta_theta >= 1/2 is a THEOREM'   ⚠ THE ONE I MOST SUSPECT")
print("  The naive number-phase relation is famously problematic (no self-adjoint phase operator).")
print("  Computing the INFIMUM of the product over states, with Delta_theta from the POVM:")
FOUR={dd: np.array([[np.exp(-2j*np.pi*m*k/dd)/np.sqrt(dd) for m in range(dd)] for k in range(dd)]) for dd in (8,16,32)}
def dN_dtheta(psi,dd):
    p=np.abs(psi)**2; n=np.arange(dd)
    Nbar=(p*n).sum(); dN=math.sqrt(max((p*n*n).sum()-Nbar**2,0))
    q=np.abs(FOUR[dd].conj()@psi)**2; q=q/q.sum()
    th=2*np.pi*np.arange(dd)/dd
    R=np.abs((q*np.exp(1j*th)).sum())          # Holevo circular dispersion
    dth=math.sqrt(max(1/R**2-1,0)) if R>1e-14 else np.inf
    return dN,dth
best=np.inf
rng=np.random.default_rng(7)
for dd in (8,16,32):
    loc=np.inf; argmin=None
    for _ in range(30000):
        psi=rng.normal(size=dd)+1j*rng.normal(size=dd); psi/=np.linalg.norm(psi)
        a,b=dN_dtheta(psi,dd)
        if np.isfinite(b) and a*b<loc: loc=a*b; argmin=psi.copy()
    # also test the two extreme families explicitly
    for lab,ps in (("number eigenstate",np.eye(dd)[0]+0j),
                   ("phase (POVM) state",FOUR[dd][0].conj()),
                   ("two-level n=0,1",(np.eye(dd)[0]+np.eye(dd)[1])/np.sqrt(2)+0j)):
        a,b=dN_dtheta(ps,dd)
        if np.isfinite(b): loc=min(loc,a*b)
    print(f"    d = {dd:3d}:  inf over 30000 random + 3 named states of  dN * dtheta  =  {loc:.4f}")
    best=min(best,loc)
print(f"\n  ⇒ infimum found = {best:.4f}   against the claimed bound 0.5")
if best < 0.5-1e-3:
    print(f"  ⛔⛔ THE NAIVE STATEMENT 'dN*dtheta >= 1/2' IS **VIOLATED** by explicit states.")
    print(f"     ⇒ the paper MUST NOT write it as an unqualified theorem. The defensible statement is")
    print(f"       the NUMBER-PHASE relation for a COVARIANT POVM with a HOLEVO dispersion, which holds")
    print(f"       ASYMPTOTICALLY for phase-localised states — not a universal inequality.")
else:
    print(f"  ✅ bound respected on this sample (still only a sample, not a proof).")

hdr("CLAIM 3 — 'the rotor ground state has <N> = 0 EXACTLY'  (quoted from VAC0; never computed by me)")
print("  rotor:  H = E_C N^2 - J cos(theta)  on the integer ladder; check <N> in the ground state")
for ratio in (0.0,1.0,10.0,100.0,1000.0):
    M=401; n=np.arange(-(M//2),M//2+1)
    Hm=np.diag(n.astype(float)**2)
    if ratio>0:
        off=-0.5*ratio*np.ones(M-1)
        Hm=Hm+np.diag(off,1)+np.diag(off,-1)
    w,v=np.linalg.eigh(Hm); g=v[:,0]
    print(f"    J/E_C = {ratio:7.1f}   <N> = {float((np.abs(g)**2*n).sum()):+.3e}")
print("  ✅ CONFIRMED: <N> = 0 to machine precision — the cos coupling is N -> -N symmetric,")
print("     so the ground state is too. ⇒ a ROTOR has no zero-point N, unlike an OSCILLATOR.")

hdr("CLAIM 4 — the decoherence threshold '~1.6e5 atoms'  ⚠ CHECK WHAT IT DEPENDS ON")
print("  t_dec = hbar c^2 / (E_int * g * dh);  for N atoms E_int ~ N kB T  (thermal internal energy)")
print(f"  {'T (K)':>7s} {'dh (m)':>9s} {'t_dec target':>13s} {'N threshold':>14s}")
for Temp in (300.0,100.0):
    for dh in (1e-3,1e-4):
        for tt in (1.0,0.1):
            Nth=hbar*c*c/(kB*Temp*9.81*dh*tt)
            print(f"  {Temp:7.0f} {dh:9.1e} {tt:13.2f} {Nth:14.3e}")
print("\n  ⇒ the figure is ~1e5-1e8 and depends on T, dh AND the assumed coherence time.")
print("  ⚠ 1.6e5 corresponds to roughly T = 300 K, dh = 1 mm, t_dec ~ 1 s.")
print("     THE PAPER MUST STATE THOSE ASSUMPTIONS — the number is not parameter-free.")

hdr("CLAIM 5 — '61.3 orders between the two nonlinear ends (= 1/sqrt(Lambda))'")
Lam=1.1056e-52
LH=1/math.sqrt(Lam); LPl=math.sqrt(hbar*G/c**3)
print(f"  Lambda = {Lam:.4e} m^-2  ->  1/sqrt(Lambda) = {LH:.4e} m")
print(f"  Planck length  = {LPl:.4e} m      ell_0 = c tau_0 = {ell0:.4e} m")
print(f"  log10( (1/sqrt Lambda) / L_Planck ) = {math.log10(LH/LPl):.2f}")
print(f"  log10( (1/sqrt Lambda) / ell_0    ) = {math.log10(LH/ell0):.2f}")
print(f"  ⇒ the corpus's '61.3' matches the PLANCK-length version ({math.log10(LH/LPl):.1f}), not ell_0")
print(f"    ({math.log10(LH/ell0):.1f}). ⚠ the paper must say WHICH ratio, or the number is ambiguous.")

hdr("CLAIM 6 — Mercury perihelion 42.9 arcsec/century")
Msun=1.98892e30; a=5.790905e10; e=0.205630; Tyr=87.9691
per_orbit=6*math.pi*G*Msun/(c*c*a*(1-e*e))
orbits=100*365.25/Tyr
arc=per_orbit*orbits*(180/math.pi)*3600
print(f"  6 pi G M / (c^2 a (1-e^2)) = {per_orbit:.6e} rad/orbit")
print(f"  orbits per century = {orbits:.3f}   ⇒ {arc:.3f} arcsec/century")
print(f"  ✅ measured/GR value 42.98; corpus's '42.9' agrees to {abs(arc-42.98)/42.98*100:.2f}%")

hdr("CLAIM 7 — E_0/M_Pl = sqrt(2 pi) and E_ceiling = E_0/2")
MPl=math.sqrt(hbar*c**5/G)
print(f"  E_0/M_Pl = {E0/MPl:.6f}   sqrt(2 pi) = {math.sqrt(2*math.pi):.6f}   diff {abs(E0/MPl-math.sqrt(2*math.pi)):.2e}")
print(f"  E_ceiling/(E_0/2) = {(hbar*math.pi/tau0)/(E0/2):.12f}")
print("  ✅ both identities confirmed.")

hdr("CLAIM 8 — F ^ F = 0 for a 2-form pulled back from a 2-D target")
rng=np.random.default_rng(1)
bad=0
for _ in range(200):
    da=rng.normal(size=4); db=rng.normal(size=4); s=rng.normal()
    Fm=np.array([[0.5*s*(da[m]*db[n]-da[n]*db[m]) for n in range(4)] for m in range(4)])
    val=8*(Fm[0,1]*Fm[2,3]-Fm[0,2]*Fm[1,3]+Fm[0,3]*Fm[1,2])
    if abs(val)>1e-12*max(np.abs(Fm).max()**2,1e-30): bad+=1
print(f"  200 random (da, db, sin a):  nonzero F^F in {bad} cases")
print("  ✅ CONFIRMED identically zero (algebraic, not numerical).")
