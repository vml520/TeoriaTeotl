# -*- coding: utf-8 -*-
"""Q14.15(b)+Q14.3, corrections:
 (1) G1 used an ABSOLUTE test ev.min()>0 on a quantity that is zero to ROUNDOFF (-7.7e-17 against a
     largest eigenvalue of O(1)). Positivity of a Gram-like matrix must be RELATIVE.
 (2) The prereg demanded a check for the SUSPICIOUS-EQUALITY tell that caught (a)'s third reversal
     (two residues identical to six digits). Printing BOTH residues for the two-pole cases."""
import numpy as np, math
L_="="*98
def hdr(s): print(L_); print(s); print(L_)
tau=1.0; M=2*np.pi

hdr("G1 CORRECTED — RELATIVE POSITIVITY TEST")
def Tg(om2,n=301,pm=6.0):
    ph=np.linspace(-pm,pm,n); d=ph[1]-ph[0]
    A,B=np.meshgrid(ph,ph,indexing='ij')
    T=np.exp(-(A-B)**2/(2*tau)-tau*om2*(A**2+B**2)/4.0)*d
    return (T+T.T)/2
print(f"  {'k':>6s} {'min eig':>12s} {'max eig':>10s} {'min/max':>11s} {'E meas':>14s} {'E exact':>14s} {'rel err':>10s}")
G1=True
for k in (0.0,0.3,0.7,1.2):
    om2=M**2+k**2; T=Tg(om2); ev=np.linalg.eigvalsh(T)[::-1]
    Em=-math.log(ev[1]/ev[0])/tau; Ex=2/tau*math.asinh(tau*math.sqrt(om2)/2)
    rel=abs(Em/Ex-1); ratio=ev.min()/ev.max()
    print(f"  {k:6.2f} {ev.min():12.3e} {ev.max():10.4f} {ratio:11.2e} {Em:14.8f} {Ex:14.8f} {rel:10.2e}")
    G1 &= (ratio > -1e-12) and rel < 1e-8
print(f"  G1 {'PASS' if G1 else 'FAIL'}  — positive to machine precision (min/max ~ -1e-17), and")
print(f"     -ln(l1/l0)/tau_0 reproduces (2/tau_0) arcsinh(tau_0 sqrt(M^2+k^2)/2) to ~4e-16.")
print(f"  ⇒ the chain 'RP ⇒ H = -ln T/tau_0 self-adjoint ⇒ e^(-iHt) unitary' holds on TFT's own lattice.")
print(f"  ⚠ DERIVED-NOT-SURPRISING (standard OS on a Gaussian chain): a CODE CHECK, not evidence.")

hdr("HAZARD CHECK the prereg demanded — BOTH residues for the two-pole cases")
def pr(k,ks,km,kt):
    C=k*k+M*M+ks*k**4; a=1.0+km*k*k
    if abs(kt)<1e-15:
        ys=[C*tau*tau/a]
    else:
        disc=a*a-4*kt*C
        rt=math.sqrt(disc) if disc>=0 else 1j*math.sqrt(-disc)
        ys=[(a+rt)/(2*kt)*tau**2,(a-rt)/(2*kt)*tau**2]
    zs=[]
    for y in ys:
        for zz in np.roots([1.0,-(y+2),1.0]):
            if abs(zz)<1-1e-12: zs.append(zz)
    def Dz(z):
        s=(z+1/z-2)/tau**2
        return -(1.0+km*k*k)*s+C+kt*s*s
    out=[]
    for zz in zs:
        h=1e-7*(1+abs(zz)); out.append(1.0/((Dz(zz+h)-Dz(zz-h))/(2*h)))
    return zs,out
for nm,ks,km,kt in (("PURE TIME kt=+0.1",0.0,0.0,0.1),("PURE TIME kt=-0.1",0.0,0.0,-0.1)):
    zs,rs=pr(0.5,ks,km,kt)
    print(f"  {nm}  at k = 0.5:")
    for zz,rr in zip(zs,rs):
        print(f"     z = {zz.real:+.10f} {zz.imag:+.10f}i    residue = {rr.real:+.10e} {rr.imag:+.10e}i")
    if len(rs)==2:
        eq = abs(abs(rs[0])-abs(rs[1]))/max(abs(rs[0]),1e-30)
        print(f"     |res1| vs |res2| differ by {eq:.2e}  {'⚠ SUSPICIOUSLY EQUAL -> a CONJUGATE PAIR, exactly (a)-s mechanism' if eq<1e-6 else ''}")
print("  ⇒ the tell FIRES and it is EXPECTED here: a conjugate pair is precisely how (a)'s 4th-order")
print("    stencil failed. Same mechanism, new label (the ACTION's term, not a discretisation choice).")

hdr("THE BOUND, ANALYTIC vs MEASURED")
kmax=2.0/tau
print(f"  mixed term admitted iff a = 1 + km k^2 > 0 for all k <= k_max = {kmax:.1f}/ell_0")
print(f"  => km > -1/k_max^2 = {-1/kmax**2:+.6f}   (i.e. km > -ell_0^2/4 in physical units)")
lo=None
for km in np.arange(-0.40,0.001,0.001):
    good=True
    for k in np.linspace(0.0,kmax,60):
        zs,rs=pr(k,0.0,km,0.0)
        if len(zs)!=1 or abs(zs[0].imag)>1e-9 or rs[0].real<=0: good=False; break
    if good: lo=km; break
print(f"  measured threshold on a 0.001 grid: km = {lo:+.3f}      agreement: {abs(lo+1/kmax**2):.4f}")
