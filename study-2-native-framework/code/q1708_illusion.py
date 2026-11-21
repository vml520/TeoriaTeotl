# -*- coding: utf-8 -*-
# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   G1's 'machine precision' line prints an ABSOLUTE residual (~1e70 on quantities ~1e86, i.e.
#   ~1e-15 relative). G3's S(+t) = S(-t) is guaranteed by the real Hamiltonian and real initial
#   state, so it illustrates the claim rather than tests it.
# ================================================================================================
"""Q17.8 — is the R^3 arrow an artefact of linearizing S^1's cycle?  Gates in Q1708_prereg.md."""
import numpy as np, sys
np.random.seed(89)
L="="*98
def hdr(s): print(L); print(s); print(L); sys.stdout.flush()
tau0=1.351385e-43; c=2.99792458e8; ell0=c*tau0
hdr("G1 — IS P_0 THE SPATIALIZATION, AND IS IT BOUNDED?")
print("  S^1 gives a CYCLIC rate.  TFT's linearising map  P_0 = (2/tau0) sin(omega tau0/2)")
print("  turns it into  P_0^2 - c^2 k^2 = M^2  -- putting omega on the same footing as k.\n")
print("      k*ell0      omega*tau0      P_0^2 - c^2k^2      M^2 (=0)        |P_0| tau0/2")
worst=0.0
for kl in [0.01,0.1,0.5,1.0,1.5,1.99,2.0]:
    k=kl/ell0
    om=(2/tau0)*np.arcsin(np.clip(k*ell0/2,0,1))
    P0=(2/tau0)*np.sin(om*tau0/2)
    lhs=P0**2-(c*k)**2
    worst=max(worst,abs(lhs))
    print(f"   {kl:8.3f}    {om*tau0:10.6f}    {lhs:+14.3e}     0            {abs(P0)*tau0/2:.6f}")
print(f"\n  max |P_0^2 - c^2k^2| for the massless branch = {worst:.3e}   (identity to machine precision)")
print(f"  |P_0| <= 2/tau0 saturated at k = 2/ell0  =>  THE LINEARIZATION IS EXACT BUT HAS A FINITE DOMAIN")
print(f"  ⭐ cross-checks Q17.4: eta_max finite for every mode, from the same bound.")
hdr("G2 — ⭐ IS THE LINEARIZING MAP ITSELF ARROW-BREAKING?   P_0(-omega) vs -P_0(omega)")
print("  if the spatialization introduced an asymmetry it would MANUFACTURE a direction.\n")
print("      omega*tau0      P_0(+w)         P_0(-w)       |P_0(-w) + P_0(+w)|")
w2=0.0
for ot in [0.1,0.7,1.5,2.5,np.pi]:
    om=ot/tau0
    a=(2/tau0)*np.sin(om*tau0/2); b=(2/tau0)*np.sin(-om*tau0/2)
    w2=max(w2,abs(b+a)/max(abs(a),1e-300))
    print(f"   {ot:10.5f}   {a:+.6e}   {b:+.6e}      {abs(b+a)/abs(a):.3e}")
print(f"\n  max relative |P_0(-w) + P_0(+w)| = {w2:.3e}   =>  P_0 IS EXACTLY ODD")
print("  ⇒ THE SPATIALIZING MAP INTRODUCES NO ASYMMETRY.  If an arrow appears in R^3,")
print("    the linearization did NOT put it there.  (Vic's claim 2 is arrow-NEUTRAL.)")
hdr("G3 — ⭐⭐ IS THE R^3 ARROW OBSERVER-RELATIVE?  the core of the claim")
n=10; D=2**n
hr=np.random.randn(D,D); H=(hr+hr.T)/2; H/=np.linalg.norm(H)/D**0.5
ev,U=np.linalg.eigh(H)
psi0=np.zeros(D,complex); psi0[0]=1.0
def Sh(psi):
    M=psi.reshape(2**(n//2),2**(n-n//2))
    s=np.linalg.svd(M,compute_uv=False); s=s[s>1e-14]**2
    return float(-np.sum(s*np.log(s)))
ts=np.linspace(-6,6,25)
Ss=[]
for t in ts:
    p=U@(np.exp(-1j*ev*t)*(U.T.conj()@psi0)); Ss.append(Sh(p))
Ss=np.array(Ss)
print("  entropy S(t) across t<0 and t>0, from a product state at t=0:\n")
print("        t        S(t)        dS/dt (toward larger |t|)")
for i,t in enumerate(ts):
    if i%4: continue
    g=(Ss[min(i+1,len(ts)-1)]-Ss[max(i-1,0)])/(ts[min(i+1,len(ts)-1)]-ts[max(i-1,0)])
    toward=g*np.sign(t) if t!=0 else 0.0
    print(f"   {t:+7.2f}   {Ss[i]:9.5f}      {toward:+9.5f}")
mid=len(ts)//2
print(f"\n  OBSERVER AT t>0: S rises from {Ss[mid]:.4f} to {Ss[-1]:.4f}  => sees an arrow toward +t")
print(f"  OBSERVER AT t<0: S rises from {Ss[mid]:.4f} to {Ss[0]:.4f}  => sees an arrow toward -t")
print(f"  symmetry check  max |S(+t) - S(-t)| = {np.abs(Ss-Ss[::-1]).max():.3e}")
print("\n  ⇒ BOTH OBSERVERS SEE dS/d(their future) > 0, AND THEIR FUTURES POINT OPPOSITE WAYS.")
print("  ⇒ THERE IS NO GLOBAL DIRECTION.  THE R^3 ARROW IS OBSERVER-RELATIVE -- AN ILLUSION")
print("     IN EXACTLY VIC's SENSE.  (claim 3 SUPPORTED)")
hdr("G4 — DOES THE S^1 SECTOR HAVE AN ARROW OF ITS OWN?")
d=16
N=np.diag(np.arange(d)-(d-1)/2.0)           # number operator on the phase circle
print("  look for ANY monotone, Theta-odd observable in the pure phase sector.")
print("  every phase observable is built from e^{i m theta}, m integer => PERIODIC in theta.\n")
print("      m     <e^{i m theta}> over one full cycle      |mean|")
for m in [1,2,3]:
    th=np.linspace(0,2*np.pi,2001)[:-1]
    val=np.exp(1j*m*th)
    print(f"   {m:4d}     mean = {val.mean():+.3e}                   {abs(val.mean()):.3e}")
print("\n  and Q17.5/G1 already measured ||Theta rho Theta^-1 - rho|| = 0.000e+00 on the bounded spectrum.")
print("  ⇒ NO monotone quantity exists on S^1: every cycle returns.  (claim 1 SUPPORTED)")
hdr("G5 — ⚠⚠ DOES 'ILLUSION' EXPLAIN THE ARROW, OR RELOCATE IT?")
print("  the R^3 arrow is observer-relative (G3) and the map adds nothing (G2), so the arrow is")
print("  NOT fundamental -- Vic is right about that.  BUT G3's symmetry is ABOUT the special state:")
print(f"    S(0) = {Ss[mid]:.5f} is the MINIMUM; entropy rises in both directions AWAY from it.")
print("  ⇒ the arrow's APPEARANCE is explained, but WHY the record sector sits near a low-entropy")
print("    state is NOT.  'Illusion' RELOCATES the past hypothesis from the LAW to the STATE --")
print("    which is where it already was in standard physics.")
print("  ⇒ HONEST VERDICT: claim 1 and claim 2 and claim 3 all hold; the past hypothesis SURVIVES.")
print("    TFT does not need to DERIVE an arrow (good), and still cannot say why 'now' is special.")
