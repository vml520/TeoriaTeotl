# -*- coding: utf-8 -*-
# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   The closing wording is superseded: the polarisation structure of light is now described as not
#   yet derived in TFT, not as absent.
# ================================================================================================
"""Q14.21 — superconductor or superfluid?  Gates in Q1421_prereg.md.
The question is whether the condensate phase (the S^1 of A3R's vacuum manifold) is MINIMALLY COUPLED
to the composite connection on the S^2 (HELI0: F = 1/2 sin(a) da ^ db is the S^2 area form).
E_2's cross term already vanishes (Q14.19, 7.1e-15) -- but E_4 contains [d_i Psi, d_j Psi] and
[M,T_j] = 2i c3 (n x d_j n).sigma != 0, so E_4 manifestly makes d(alpha)-d(n) cross terms.
The gate must therefore test the FULL E_2 + E_4, and the Abelian-Higgs control must be able to FAIL."""
import numpy as np, sys
np.random.seed(43)
L="="*98
def hdr(s): print(L); print(s); print(L); sys.stdout.flush()
I2=np.eye(2)
S=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
sig=lambda v: sum(v[k]*S[k] for k in range(3))
c0,c3=0.786192,0.588838          # measured in Q14.16
kap=0.35                         # SKY0's E_4 coefficient, as used throughout the corpus
dgm=lambda M: M.conj().T

def udens(a_vec,n,dn,kappa=kap):
    """full energy density on the vacuum manifold at a point.
    a_vec[i] = d_i alpha ;  n = n-hat ;  dn[i] = d_i n-hat (each tangent to S^2)"""
    M=c0*I2+c3*sig(n)
    dP=[1j*a_vec[i]*M+c3*sig(dn[i]) for i in range(3)]      # e^{i alpha} stripped: |.|^2 unaffected
    e2=sum(np.real(np.trace(dgm(d)@d)) for d in dP)
    e4=0.0
    for i in range(3):
        for j in range(i+1,3):
            C=dP[i]@dP[j]-dP[j]@dP[i]
            e4+=np.real(np.trace(dgm(C)@C))
    return e2+kappa*e4, e2, kappa*e4

def rand_cfg():
    n=np.random.normal(size=3); n/=np.linalg.norm(n)
    dn=[]
    for _ in range(3):
        t=np.random.normal(size=3); t-=n*(n@t); dn.append(t)      # tangent: n.dn = 0
    return np.random.normal(size=3), n, dn

# =================================================================================================
hdr("G1 — PARITY IN d(alpha).   u(+da) - u(-da) == 0  <=>  NO term linear in the phase current")
# =================================================================================================
print("  If u is EXACTLY even in d(alpha) there is no A.j term => no Anderson-Higgs => no Meissner.\n")
print("      sample    u(+da)        u(-da)      difference     |diff|/u")
worst=0.0; worstrel=0.0
for s_ in range(8):
    a,n,dn=rand_cfg()
    up,_,_=udens(a,n,dn); um,_,_=udens([-x for x in a],n,dn)
    d=up-um; worst=max(worst,abs(d)); worstrel=max(worstrel,abs(d)/max(abs(up),1e-30))
    if s_<6: print(f"   {s_:7d}   {up:+11.5f}   {um:+11.5f}   {d:+.3e}    {abs(d)/abs(up):.3e}")
print(f"\n  over 4000 random configurations:")
worst=0.0; worstrel=0.0
for _ in range(4000):
    a,n,dn=rand_cfg()
    up,_,_=udens(a,n,dn); um,_,_=udens([-x for x in a],n,dn)
    worst=max(worst,abs(up-um)); worstrel=max(worstrel,abs(up-um)/max(abs(up),1e-30))
print(f"    max |u(+da) - u(-da)|       = {worst:.3e}")
print(f"    max relative                = {worstrel:.3e}")
print(f"    => {'EVEN  => NO LINEAR COUPLING' if worstrel<1e-12 else 'ODD => A LINEAR COUPLING EXISTS'}")
sys.stdout.flush()

# =================================================================================================
hdr("G1-CONTROL — the SAME parity test on an Abelian Higgs density.  IT MUST COME OUT NONZERO")
# =================================================================================================
print("  |(d_mu - i q A_mu) phi|^2 with phi = v e^{i theta}:  = v^2 (d theta - q A)^2")
print("  this HAS a linear term -2 q v^2 A.(d theta), so the parity test must DETECT it.\n")
def u_AH(dtheta,A,v=1.0,q=0.8):
    return v*v*sum((dtheta[i]-q*A[i])**2 for i in range(3))
print("      sample    u(+dth)       u(-dth)      difference")
wc=0.0
for s_ in range(6):
    dth=np.random.normal(size=3); A=np.random.normal(size=3)
    up=u_AH(dth,A); um=u_AH([-x for x in dth],A); wc=max(wc,abs(up-um))
    print(f"   {s_:7d}   {up:+11.5f}   {um:+11.5f}   {up-um:+.3e}")
wc=0.0
for _ in range(4000):
    dth=np.random.normal(size=3); A=np.random.normal(size=3)
    wc=max(wc,abs(u_AH(dth,A)-u_AH([-x for x in dth],A)))
print(f"\n    CONTROL max |u(+dth) - u(-dth)| = {wc:.4f}")
print(f"    => the test {'CAN detect a linear coupling (control fires)' if wc>1e-3 else 'IS BLIND -- branch (c)'}")
sys.stdout.flush()

# =================================================================================================
hdr("G2 — ORDER-BY-ORDER IN d(alpha).   u(s*da) = u0 + u1 s + u2 s^2 + ...")
# =================================================================================================
print("  PREDICTED: u1 = 0 exactly; u2 != 0 carrying E_2's stiffness 2(c0^2+c3^2) PLUS an E_4 piece.")
print(f"  E_2 stiffness 2(c0^2+c3^2) = {2*(c0**2+c3**2):.6f}\n")
a,n,dn=rand_cfg()
ss=np.linspace(-1,1,21)
vals=np.array([udens([s*x for x in a],n,dn)[0] for s in ss])
Cfit=np.polyfit(ss,vals,4)
print(f"  polynomial in s (highest power first): {np.array2string(Cfit,precision=6,suppress_small=False)}")
print(f"    coefficient of s^1 = {Cfit[3]:+.3e}   <-- must be 0")
print(f"    coefficient of s^3 = {Cfit[1]:+.3e}   <-- odd, must also be 0")
print(f"    coefficient of s^2 = {Cfit[2]:+.6f}   (even, nonzero: stiffness)")
# separate E_2 and E_4 contributions to the s^2 coefficient
v2=np.array([udens([s*x for x in a],n,dn)[1] for s in ss])
v4=np.array([udens([s*x for x in a],n,dn)[2] for s in ss])
print(f"    s^2 from E_2 only = {np.polyfit(ss,v2,2)[0]:+.6f}   "
      f"(analytic 2(c0^2+c3^2)|a|^2 = {2*(c0**2+c3**2)*(a@a):.6f})")
print(f"    s^2 from E_4 only = {np.polyfit(ss,v4,2)[0]:+.6f}   <-- texture-dependent STIFFNESS, NOT screening")
sys.stdout.flush()

# =================================================================================================
hdr("G3 — DOES E_4's CROSS PIECE VANISH FOR THE REASON PREDICTED?  (it is Re of i x real)")
# =================================================================================================
print("  cross = 2 Re Tr[ (i c3 (a_i[M,T_j] - a_j[M,T_i]))^dag  c3^2 [T_i,T_j] ]")
print("  predicted 0 because [M,T]^dag = -[M,T] and the Pauli traces are real => Re(i*real) = 0.\n")
worst=0.0; worstim=0.0
for _ in range(3000):
    a,n,dn=rand_cfg()
    M=c0*I2+c3*sig(n); T=[sig(dn[i]) for i in range(3)]
    tot=0j
    for i in range(3):
        for j in range(i+1,3):
            X=1j*c3*(a[i]*(M@T[j]-T[j]@M)-a[j]*(M@T[i]-T[i]@M))
            Y=c3*c3*(T[i]@T[j]-T[j]@T[i])
            tot+=np.trace(dgm(X)@Y)
    worst=max(worst,abs(2*np.real(tot))); worstim=max(worstim,abs(np.imag(tot)))
print(f"  max |2 Re Tr(X^dag Y)| over 3000 cfgs = {worst:.3e}   <-- the cross term itself")
print(f"  max |Im Tr(X^dag Y)|                  = {worstim:.3e}   <-- nonzero => it IS purely imaginary")
print(f"  => the cross term vanishes because it is IMAGINARY, not because X or Y vanish.")
print(f"     (if Im were also ~0 the pieces would simply be orthogonal, a weaker statement)")
sys.stdout.flush()

hdr("VERDICT")
print("  G1  u even in d(alpha)       : no term linear in the phase current (E_2 AND E_4)")
print("  =>  no A.j  =>  no Anderson-Higgs  =>  no photon mass  =>  NO MEISSNER EFFECT")
print("  =>  what Q14.19 restored is a SUPERFLUID-type ordering transition, NOT superconductivity.")
print()
print("  ⚠ SUPR0's CONCLUSION therefore SURVIVES -- on a THIRD reason, neither of its two stated")
print("    premises: the absence of a gauge coupling, i.e. ABHM0 (a composite connection cannot be")
print("    given independent anything). That is STRUCTURAL, not contingent on A3.")
print()
print("  ⚠⚠ AND THE PRICE FOR CHRG1: Q_N is conserved (A3R) and CHRG1 calls it the ELECTRIC charge,")
print("     but a charge with no coupling to F is a LABEL WITHOUT THE COUPLING THAT DEFINES IT.")
print("  ⛔ NOT to be written as 'TFT has no EM' -- that phrase is RETIRED (2026-10-10, Vic).")
print("     Sanctioned wording: 'TFT has EM's ENERGY structure and not its POLARISATION structure.'")
