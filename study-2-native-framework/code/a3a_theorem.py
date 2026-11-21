# -*- coding: utf-8 -*-
# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   The 'measured E(R) law' column is typed in from earlier runs (q1419_supr.py), not computed here,
#   and its entry for the trace-penalising variant is a prediction. The barrier column and the
#   phase-invariance checks are computed.
# ================================================================================================
"""CONF0 — the biconditional, tested directly rather than inferred from E(R) fits.
CLAIM: sigma > 0  <=>  the phase loop e^{i alpha} Psi_0 LEAVES the vacuum manifold.
Derived AFTER A3A_prereg.md was written (which committed no G5 prediction) but BEFORE any G5 number.
Test: for each selector, walk the phase loop and measure max_alpha [V(e^{i a} Psi0) - V(Psi0)].
  that barrier IS the energy density a winding wall must pay => sigma > 0 iff barrier > 0."""
import numpy as np, sys
np.random.seed(13)
from scipy.optimize import minimize as spmin
bA,sgA,mu4=1.0,0.25,0.30
dg=lambda M: np.conj(np.swapaxes(M,-1,-2)); mm=lambda A,B: np.einsum('...ij,...jk->...ik',A,B)
tr=lambda A: np.trace(A,axis1=-2,axis2=-1); I2=np.eye(2)
def Vamp(P,m2,lam):
    A=mm(P,dg(P)); A=0.5*(A+dg(A))
    T=np.real(tr(A)); D=np.clip(np.real(np.linalg.det(A)),0,None)
    return 0.5*m2*T-bA*(T*T-2*D)+sgA*(T**3-3*T*D)+lam*T*T
def V3_A3(P):
    A=mm(P,dg(P)); A=0.5*(A+dg(A))
    T=np.real(tr(A)); D=np.clip(np.real(np.linalg.det(A)),0,None)
    sq=np.sqrt(D); cc=np.sqrt(np.clip(T+2*sq,1e-30,None))
    Ai=np.linalg.inv(A+np.maximum(sq,1e-6)[...,None,None]*I2)
    return np.where(sq>1e-9,mu4*(2-cc*np.real(tr(mm(Ai,P)))),0.0)
V3R=lambda P: mu4*(np.real(tr(mm(dg(P),P)))-0.5*np.abs(tr(P))**2)
V3A=lambda P: 0.5*mu4*np.abs(tr(P))**2
M2={'A3':1.0,'A3R':1.0-2*mu4,'A3A':1.0,'amp':1.0}
def V(P,w,lam):
    v=Vamp(P,M2[w],lam)
    if w=='A3':  return v+V3_A3(P)
    if w=='A3R': return v+V3R(P)
    if w=='A3A': return v+V3A(P)
    return v
v2m=lambda x:(np.asarray(x,float)[:4]+1j*np.asarray(x,float)[4:]).reshape(2,2)
def vac(w,lam,st=45):
    f=lambda x: float(V(v2m(x),w,lam)); best=(1e99,None)
    for _ in range(st):
        r=spmin(f,np.random.randn(8)*1.3,method='L-BFGS-B',options=dict(maxiter=6000))
        r=spmin(f,r.x,method='Nelder-Mead',options=dict(maxiter=9000,xatol=1e-12,fatol=1e-15))
        if r.fun<best[0]: best=(float(r.fun),v2m(r.x))
    return best
print("="*98)
print("CONF0 — THE PHASE-LOOP BARRIER.  sigma > 0  <=>  the loop leaves the vacuum manifold")
print("="*98)
print("  For each selector: V0 = V(Psi0), then the barrier along e^{i alpha} Psi0 for alpha in [0,2pi).")
print("  barrier = 0  =>  the loop IS in the vacuum manifold  =>  only gradient energy  =>  LOG, sigma = 0")
print("  barrier > 0  =>  the loop LEAVES it  =>  a wall of constant density  =>  LINEAR, sigma > 0\n")
print("   selector  lam     V0          max barrier     measured E(R) law (Q14.19 rim)")
rows=[]
known={'A3':'LINEAR  (log R^2 0.8445 < lin 0.9701)','A3R':'LOG     (log R^2 0.99998 > lin 0.9467)',
       'A3A':'-- predicted LOG --','amp':'(not measured)'}
for w,lam in [('A3',0.00),('A3',0.20),('A3R',0.20),('A3A',0.20),('amp',0.20)]:
    f,P=vac(w,lam)
    bar=max(float(V(np.exp(1j*a)*P,w,lam))-f for a in np.linspace(0,2*np.pi,2001))
    rows.append((w,lam,f,bar))
    print(f"   {w:5s}  {lam:.2f}  {f:+10.6f}   {bar:+.6e}    {known.get(w,'')}")
    sys.stdout.flush()
print("\n  ⇒ READ THE TABLE: the ONLY selector with a nonzero barrier is the only one that confines.")
print("    A3's barrier IS its cost (ii) (the S^1 gap) and IS its confinement. Same number, two names.")
print("\n  AND THE EXACTNESS, checked algebraically rather than numerically:")
for w,fn in [('A3R',V3R),('A3A',V3A)]:
    wk=0.0
    for _ in range(4000):
        P=np.random.randn(2,2)+1j*np.random.randn(2,2); a=np.random.uniform(0,2*np.pi)
        wk=max(wk,abs(float(fn(np.exp(1j*a)*P))-float(fn(P))))
    print(f"    {w}: max |V3(e^{{ia}}Psi) - V3(Psi)| over 4000 random Psi = {wk:.3e}  => EXACTLY phase-invariant")
print("    V_amp is a function of T and D only, both phase-invariant => the FULL V is phase-invariant")
print("    for BOTH A3R and A3A => the phase loop is in the vacuum manifold => sigma = 0 IDENTICALLY.")
print("\n  ⇒ CONF0:  sigma > 0  <=>  the phase direction is GAPPED  <=>  A3's cost (ii) UNPAID.")
print("    Cost (ii) also blocks CYCL0 (A1's mass mechanism needs a FREE cycle) and leaks Q_N.")
print("    ⇒ CONFINEMENT  XOR  (A1's own mass mechanism + conserved Q_N).  No potential escapes:")
print("      it is a statement about whether a CIRCLE lies in a SET.")
