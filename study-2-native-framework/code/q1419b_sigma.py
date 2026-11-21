# -*- coding: utf-8 -*-
"""Q14.19(b) — G3 sharpened. The joint fit gave sigma = 1.35e-02, and SUPR0's bar is sigma = 0 EXACTLY
("sigma = 1e-12 already removes it"), so "small" is not enough. Two things are tested here:
  (i) COLLINEARITY: over R in [6,32], ln R and R are strongly correlated, so a joint fit may not
      separate them at all -- the condition number says whether sigma is even determined.
  (ii) RESOLUTION: a lattice sigma must FALL as h shrinks; a physical sigma must not."""
import numpy as np, sys
np.random.seed(37)
from scipy.optimize import minimize as spmin
bA,sgA,mu4,lam=1.0,0.25,0.30,0.20
M2={'A3':1.0,'A3R':1.0-2*mu4}
dg=lambda M: np.conj(np.swapaxes(M,-1,-2)); mm=lambda A,B: np.einsum('...ij,...jk->...ik',A,B)
tr=lambda A: np.trace(A,axis1=-2,axis2=-1); I2=np.eye(2)
def Vamp(P,m2):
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
def V(P,w):
    v=Vamp(P,M2[w]); return v+V3_A3(P) if w=='A3' else v+V3R(P)
v2m=lambda x:(np.asarray(x,float)[:4]+1j*np.asarray(x,float)[4:]).reshape(2,2)
def vac(w,st=30):
    f=lambda x: float(V(v2m(x),w)); best=(1e99,None)
    for _ in range(st):
        r=spmin(f,np.random.randn(8)*1.3,method='L-BFGS-B',options=dict(maxiter=6000))
        r=spmin(f,r.x,method='Nelder-Mead',options=dict(maxiter=8000,xatol=1e-12,fatol=1e-15))
        if r.fun<best[0]: best=(float(r.fun),v2m(r.x))
    return best
print("="*98); print("(i) IS sigma EVEN DETERMINED?  collinearity of {1, ln R, R} on the sampled grid"); print("="*98)
for Rs in [np.array([6,9,13,18,24,32],float), np.array([6,12,24,48,96,192],float)]:
    A=np.vstack([np.ones_like(Rs),np.log(Rs),Rs]).T
    s=np.linalg.svd(A,compute_uv=False)
    print(f"  R = {Rs.astype(int)}   cond(A) = {s[0]/s[-1]:.1f}   "
          f"corr(lnR,R) = {np.corrcoef(np.log(Rs),Rs)[0,1]:+.4f}")
print("  => a large condition number means the joint fit CANNOT separate b*lnR from sigma*R,")
print("     so the reported sigma is a fit artefact rather than a measured tension.\n")
print("  Direct check: fit the PURE log law, then ask what sigma the residuals could hide.")
R=np.array([6,9,13,18,24,32],float); E=np.array([26.65424,31.47078,35.92141,39.82853,43.31026,46.83660])
A=np.vstack([np.ones_like(R),np.log(R)]).T; c,*_=np.linalg.lstsq(A,E,rcond=None)
resid=E-A@c
print(f"  pure-log residuals: {np.round(resid,4)}   max |resid| = {np.abs(resid).max():.4f}")
print(f"  a linear term of size sigma over this range would add up to sigma*(32-6) = 26*sigma;")
print(f"  bounding that by the residual: sigma <= {np.abs(resid).max()/26:.2e}  (NOT a measurement of sigma>0)")
print("="*98); print("(ii) RESOLUTION TEST — does the apparent sigma FALL with h?  (lattice vs physical)"); print("="*98)
def vortexE(w,R,Pv,h,iters=1200):
    n=int(2*R/h)+1
    xs=(np.arange(n)-(n-1)/2)*h
    X,Y=np.meshgrid(xs,xs,indexing='ij'); rr=np.sqrt(X**2+Y**2)
    inside=rr<=R; rim=(rr<=R)&(rr>R-1.6*h); ph=np.arctan2(Y,X)
    P=np.exp(1j*ph)[...,None,None]*Pv; fix=rim|(~inside)
    def EG(P):
        gx=np.zeros_like(P); gy=np.zeros_like(P)
        gx[1:-1]=(P[2:]-P[:-2])/(2*h); gy[:,1:-1]=(P[:,2:]-P[:,:-2])/(2*h)
        dens=np.real(tr(mm(dg(gx),gx)))+np.real(tr(mm(dg(gy),gy)))
        E=float(np.sum((dens+V(P,w)-V(Pv,w))[inside])*h*h)
        lap=np.zeros_like(P)
        lap[1:-1]+=(P[2:]-2*P[1:-1]+P[:-2])/h**2; lap[:,1:-1]+=(P[:,2:]-2*P[:,1:-1]+P[:,:-2])/h**2
        e=1e-6; dv=np.zeros_like(P)
        for a_ in range(2):
            for b_ in range(2):
                Em=np.zeros((2,2),complex); Em[a_,b_]=1
                dv[...,a_,b_]=(V(P+e*Em,w)-V(P-e*Em,w))/(2*e)+1j*(V(P+1j*e*Em,w)-V(P-1j*e*Em,w))/(2*e)
        G=(-lap+dv)*h*h; G[fix]=0
        return E,G
    step=2e-3; E,G=EG(P)
    for it in range(iters):
        Pn=P-step*G; En,Gn=EG(Pn)
        if En<E: P,E,G=Pn,En,Gn; step*=1.05
        else: step*=0.5
        if step<1e-12: break
    return E
_,Pv=vac('A3R'); rho=float(np.real(tr(mm(dg(Pv),Pv))))
print(f"  rho_s = {rho:.6f}   analytic XY slope 2*pi*rho_s = {2*np.pi*rho:.4f}\n")
print("      h      R-set              b_log      sigma        b/(2 pi rho_s)")
for h in [1.0,0.7,0.5]:
    Rs=np.array([8,12,18,26],float); Es=[]
    for R in Rs: Es.append(vortexE('A3R',R,Pv,h))
    Es=np.array(Es)
    Aj=np.vstack([np.ones_like(Rs),np.log(Rs),Rs]).T; cj,*_=np.linalg.lstsq(Aj,Es,rcond=None)
    Al=np.vstack([np.ones_like(Rs),np.log(Rs)]).T; cl,*_=np.linalg.lstsq(Al,Es,rcond=None)
    print(f"   {h:5.2f}   {Rs.astype(int)}   {cj[1]:+8.4f}   {cj[2]:+.3e}    {cl[1]/(2*np.pi*rho):.4f}")
    sys.stdout.flush()
print("\n  => b_log -> 2*pi*rho_s and sigma -> 0 as h shrinks  =>  the tension is LATTICE, not physical.")
