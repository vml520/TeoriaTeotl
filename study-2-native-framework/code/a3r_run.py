# -*- coding: utf-8 -*-
# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   Gates G1(b) and G2 here are invalid (unconverged relaxation; a drift divided by a near-zero
#   charge) and were redone in a3r_fix.py; use those results. G5 (dE/dQ = omega) is unaffected.
# ================================================================================================
"""A3R — replacing A3.  Gates fixed in A3R_prereg.md; the AMENDMENT there (m^2 confound) was written
before any gate output was read.  A3 is the control in every gate that has one.
m2 compensation: A3R's U(1)-invariant piece is mu4*Tr(Psi^dag Psi) => m2_eff = m2 + 2*mu4.
Both versions reported: RAW (same m2, vacuum collapses) and COMP (m2 - 2*mu4, amplitude sector equal)."""
import numpy as np, sys
np.random.seed(7)
try:
    from scipy.optimize import minimize as spmin; HAVE=True
except Exception: HAVE=False
L="="*98
def hdr(s): print(L); print(s); print(L); sys.stdout.flush()

m2_0,bA,sgA,lamB,mu4 = 1.0,1.0,0.25,0.20,0.30
M2 = {'A3':m2_0, 'A3R':m2_0, 'A3Rc':m2_0-2*mu4, 'amp':m2_0}   # A3Rc = compensated
dag=lambda M: np.conj(np.swapaxes(M,-1,-2)); mm=lambda A,B: np.einsum('...ij,...jk->...ik',A,B)
tr=lambda A: np.trace(A,axis1=-2,axis2=-1); I2=np.eye(2)

def Vamp(P,m2,lam):
    A=mm(P,dag(P)); A=0.5*(A+dag(A))
    T=np.real(tr(A)); D=np.clip(np.real(np.linalg.det(A)),0,None)
    return 0.5*m2*T-bA*(T*T-2*D)+sgA*(T**3-3*T*D)+lam*T*T
def V3_A3(P,mu=mu4):
    A=mm(P,dag(P)); A=0.5*(A+dag(A))
    T=np.real(tr(A)); D=np.clip(np.real(np.linalg.det(A)),0,None)
    sq=np.sqrt(D); cc=np.sqrt(np.clip(T+2*sq,1e-30,None))
    # the coded form in feq1c computes inv() BEFORE its own where-guard, so it raises whenever an
    # optimiser steps onto det H = 0. Regularised here so A3 can be MINIMISED at all; the value
    # returned at det H = 0 is still 0, i.e. AXIOMS' own convention that A3 is undefinable => mu = 0.
    Ai=np.linalg.inv(A+np.maximum(sq,1e-6)[...,None,None]*I2); t=np.real(tr(mm(Ai,P)))
    return np.where(sq>1e-9,mu*(2-cc*t),0.0)
V3_A3R=lambda P,mu=mu4: mu*(np.real(tr(mm(dag(P),P)))-0.5*np.abs(tr(P))**2)
def Vtot(P,which,lam=lamB):
    v=Vamp(P,M2[which],lam)
    if which=='A3':  return v+V3_A3(P)
    if which in ('A3R','A3Rc'): return v+V3_A3R(P)
    return v
vec2m=lambda x:(np.asarray(x)[:4]+1j*np.asarray(x)[4:]).reshape(2,2)
m2vec=lambda P: np.concatenate([P.real.ravel(),P.imag.ravel()])
perp =lambda P: P-0.5*tr(P)[...,None,None]*I2 if P.ndim>2 else P-0.5*tr(P)*I2

def minimise(which,lam=lamB,starts=30):
    f=lambda x: float(Vtot(vec2m(x),which,lam)); best=(1e99,None)
    for s in range(starts):
        x0=np.random.randn(8)*1.3
        if HAVE:
            r=spmin(f,x0,method='L-BFGS-B',options=dict(maxiter=4000))
            r=spmin(f,r.x,method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-10,fatol=1e-13))
            xv,fv=r.x,float(r.fun)
        else:
            x=x0.copy(); step=2e-2
            for it in range(8000):
                g=np.array([(f(x+np.eye(8)[k]*1e-6)-f(x-np.eye(8)[k]*1e-6))/2e-6 for k in range(8)])
                xn=x-step*g
                if f(xn)<f(x): x=xn; step*=1.05
                else: step*=0.5
                if step<1e-13: break
            xv,fv=x,f(x)
        if fv<best[0]: best=(fv,vec2m(xv))
    return best
def hess(P0,which,lam=lamB,e=1e-4):
    x0=m2vec(P0); H=np.zeros((8,8)); f=lambda x: float(Vtot(vec2m(x),which,lam))
    for i in range(8):
        for j in range(8):
            ei=np.eye(8)[i]*e; ej=np.eye(8)[j]*e
            H[i,j]=(f(x0+ei+ej)-f(x0+ei-ej)-f(x0-ei+ej)+f(x0-ei-ej))/(4*e*e)
    return 0.5*(H+H.T)
def hs(P):
    if P is None: return (0.,0.)
    s=np.linalg.svd(P,compute_uv=False); return (float(s.min()),float(s.max()))

# =================================================================================================
hdr("G1(a) — THE ZERO SET.   analytic claim: V3R >= 0, equality IFF Psi = c*1")
# =================================================================================================
X=np.random.randn(300000,2,2)+1j*np.random.randn(300000,2,2)
v=V3_A3R(X); Pp=perp(X); alt=mu4*np.real(tr(mm(dag(Pp),Pp)))
print(f"    min over 300000 random Psi                     : {v.min():+.6e}   (claim >= 0)")
print(f"    max | mu4(T - |TrPsi|^2/2) - mu4 Tr(perp^dag perp) | : {np.abs(v-alt).max():.3e}  (forms agree)")
for lab,P in [("c*1, c=1.3+0.7i",(1.3+0.7j)*I2),("diag(0,1.3)",np.diag([0,1.3]).astype(complex)),
              ("1.3*diag(1,-1)",np.diag([1.3,-1.3]).astype(complex)),
              ("1.3*diag(e^{i pi/3},e^{-i pi/3})",1.3*np.diag([np.exp(1j*np.pi/3),np.exp(-1j*np.pi/3)]))]:
    print(f"    V3R[{lab:>33}] = {float(V3_A3R(P)):+.6f}")
cs=0.9*np.exp(1j*np.linspace(0,2*np.pi,25))
print(f"    V3R over the whole phase circle c*1: max |V3R| = {np.abs(V3_A3R(cs[:,None,None]*I2)).max():.3e}  <= EXACTLY FLAT")
sys.stdout.flush()

# =================================================================================================
hdr("G4 — DEFINABLE AT det Psi = 0?   same input, same code path, A3 as control")
# =================================================================================================
Pz=np.diag([0.0,1.3]).astype(complex)
def dV(P,which,e=1e-6):
    G=np.zeros((2,2),complex)
    for a in range(2):
        for b in range(2):
            E=np.zeros((2,2),complex); E[a,b]=1
            G[a,b]=(Vtot(P+e*E,which)-Vtot(P-e*E,which))/(2*e)+1j*(Vtot(P+1j*e*E,which)-Vtot(P-1j*e*E,which))/(2*e)
    return G
print(f"    A3R : V(diag(0,1.3)) = {float(V3_A3R(Pz)):+.6f}      max|dV/dPsi| = {np.abs(dV(Pz,'A3Rc')).max():.6e}   FINITE")
for tag,fn in [("A3  V",lambda: float(V3_A3(Pz))),("A3  dV",lambda: np.abs(dV(Pz,'A3')).max())]:
    try: print(f"    {tag} = {fn():+.6e}")
    except Exception as ex: print(f"    {tag} : {type(ex).__name__}: {ex}   <-- cost (3) reproduced")
sys.stdout.flush()

# =================================================================================================
hdr("G6 — BREAK0's FATE.   [THE HAZARD GATE -- no preferred outcome]")
# =================================================================================================
def branch(P):
    lo,hi=hs(P)
    if hi<1e-4: return "TRIVIAL  "
    return "identity " if lo/hi>0.5 else "BROKEN   "
print("   lam |        A3                     |   A3R  RAW (m2=1.0)           |   A3R  COMP (m2=0.4)")
print("       |   V_min   h1     h2  branch   |   V_min   h1     h2  branch   |   V_min   h1     h2  branch")
res={}
for lam in [0.0,0.05,0.10,0.15,0.20,0.30]:
    out=[]
    for w in ['A3','A3R','A3Rc']:
        f,P=minimise(w,lam=lam,starts=18); lo,hi=hs(P); out.append((f,lo,hi,branch(P),P))
    res[lam]=out
    print(f"  {lam:4.2f} | "+" | ".join(f"{o[0]:+8.4f} {o[1]:6.4f} {o[2]:6.4f} {o[3]}" for o in out)); sys.stdout.flush()
print("\n   CONTROL mu4 = 0 (no selector at all) -- the published lam_c must reappear near 0.1:")
for lam in [0.0,0.05,0.10,0.15,0.20]:
    f,P=minimise('amp',lam=lam,starts=18); lo,hi=hs(P)
    print(f"  {lam:4.2f} | mu4=0: V={f:+9.5f}  h1={lo:.4f} h2={hi:.4f}  {branch(P)}")
print("\n   Is the vacuum IN A3R's zero set (i.e. does A3R actually select U) at each lam?")
for lam in [0.0,0.05,0.10,0.15,0.20,0.30]:
    P=res[lam][2][4]; T=float(np.real(tr(mm(dag(P),P)))); pp=perp(P)
    r=float(np.real(tr(mm(dag(pp),pp))))/T if T>1e-12 else np.nan
    print(f"  lam={lam:4.2f}  A3R COMP: Tr(perp^dag perp)/T = {r:.3e}   {'SELECTED (U=1)' if r<1e-6 else 'NOT selected'}")
sys.stdout.flush()

# =================================================================================================
hdr("G3 — SPECTRUM AT THE VACUUM.   zero modes, and the S^1 direction specifically.  lam = 0")
# =================================================================================================
for which in ['A3','A3Rc']:
    f,P0=minimise(which,lam=0.0,starts=30)
    H=hess(P0,which,lam=0.0); w=np.linalg.eigvalsh(H); sc=np.abs(w).max()
    nz=int((np.abs(w)<1e-6*sc).sum()); lo,hi=hs(P0)
    s1=m2vec(1j*P0); s1/=np.linalg.norm(s1); curv=float(s1@H@s1)
    print(f"  {which:5s} vacuum h=({lo:.4f},{hi:.4f})  V={f:+.6f}")
    print(f"        Hessian eig = {np.array2string(w,precision=5,suppress_small=True)}")
    print(f"        gapped scale {sc:.4f}    ZERO MODES = {nz}")
    print(f"        curvature along i*Psi0 (S^1) = {curv:+.6e}   -> mass^2 = {curv/2:+.6e}")
    if which=='A3':
        print(f"        GAP0B predicted mu4/h*^2 = {mu4/hi**2:.6f}    ratio = {abs(curv/2)/(mu4/hi**2):.4f}")
    sys.stdout.flush()

# =================================================================================================
hdr("G2 — IS Q_N EXACTLY CONSERVED?   control = A3 (leaked -21587.9)")
# =================================================================================================
N=10; dx=0.7
def force(P,which):
    G=-sum((np.roll(P,-1,a)-2*P+np.roll(P,1,a))/dx**2 for a in range(3))
    e=1e-6; dv=np.zeros_like(P)
    for a in range(2):
        for b in range(2):
            E=np.zeros((2,2),complex); E[a,b]=1
            dv[...,a,b]=(Vtot(P+e*E,which)-Vtot(P-e*E,which))/(2*e)+1j*(Vtot(P+1j*e*E,which)-Vtot(P-1j*e*E,which))/(2*e)
    return -(G+dv)
QN=lambda P,Pd: float(np.sum(np.imag(tr(mm(dag(P),Pd)))))*dx**3
_,Pv=minimise('A3Rc',lam=0.0,starts=25)
base=np.tile(Pv,(N,N,N,1,1)).astype(complex)
pert=0.25*(np.random.randn(N,N,N,2,2)+1j*np.random.randn(N,N,N,2,2))
k=np.fft.fftfreq(N); M=(np.abs(k)[:,None,None]<0.25)&(np.abs(k)[None,:,None]<0.25)&(np.abs(k)[None,None,:]<0.25)
pert=np.fft.ifftn(np.fft.fftn(pert,axes=(0,1,2))*M[...,None,None],axes=(0,1,2))
P_init=base+pert
for which in ['A3','A3Rc']:
    tau=0.004; nst=1200
    try:
        Pold=P_init.copy(); Pn=P_init+0.5*tau**2*force(P_init,which); q=[]
        for n in range(nst):
            Pnew=2*Pn-Pold+tau**2*force(Pn,which)
            q.append(QN(Pn,(Pnew-Pold)/(2*tau))); Pold,Pn=Pn,Pnew
        q=np.array(q); sc=np.abs(q).max()+1e-30
        print(f"  {which:5s}: Q_N in [{q.min():+.6e}, {q.max():+.6e}]   drift/|Q|max = {(q.max()-q.min())/sc:.3e}")
        print(f"         mean dQ_N/dt = {np.mean(np.diff(q))/tau:+.6e}      total change = {q[-1]-q[0]:+.6e}")
    except Exception as ex:
        print(f"  {which:5s}: {type(ex).__name__}: {ex}")
    sys.stdout.flush()
print("\n  COVARIANCE TEST (the reason, not just the symptom): a U(1)-invariant V has")
print("  dV/dPsi^dag transforming AS Psi does.  | dV(e^{ith}Psi) - e^{ith} dV(Psi) | :")
print("     theta          A3              A3R")
for th in [0.0,0.3,0.7,np.pi/2,np.pi]:
    h=1.3
    a=np.abs(dV(h*np.exp(1j*th)*I2,'A3')-np.exp(1j*th)*dV(h*I2,'A3')).max()
    b=np.abs(dV(h*np.exp(1j*th)*I2,'A3Rc')-np.exp(1j*th)*dV(h*I2,'A3Rc')).max()
    print(f"   {th:6.3f}     {a:.6e}    {b:.6e}")
sys.stdout.flush()

# =================================================================================================
hdr("G5 — A1's MASS MECHANISM (CYCL0).  rotor Psi = h e^{iwt} 1 .  derived twice, must agree")
# =================================================================================================
print("  (i) collective coord: L = 2 a_dot^2 h^2 - V(h) => Q = 4wh^2, E = 2w^2h^2 + V, V'(h) = 4w^2 h")
print("  (ii) field eq: Psi_ddot = -(dV/dT)Psi, dV/dT = V'(h)/(4h) => same condition.  dE/dQ = w then")
print("       follows as an IDENTITY, so it is the ARBITER on the algebra, not an independent result.\n")
Vr =lambda h,which: float(Vtot(h*I2,which,0.0))
dVr=lambda h,which,e=1e-7:(Vr(h+e,which)-Vr(h-e,which))/(2*e)
def roots_h(w,which):
    hs_=np.linspace(1e-4,3.0,6000); g=np.array([dVr(h,which)-4*w*w*h for h in hs_])
    out=[]
    for i in range(len(hs_)-1):
        if g[i]==0 or g[i]*g[i+1]<0:
            lo,hi=hs_[i],hs_[i+1]
            for _ in range(200):
                mid=0.5*(lo+hi)
                if (dVr(lo,which)-4*w*w*lo)*(dVr(mid,which)-4*w*w*mid)<=0: hi=mid
                else: lo=mid
            out.append(0.5*(lo+hi))
    return out
print("     omega     h(omega)        E             Q         dE/dQ    dE/dQ / w   resid |V'-4w^2h|")
ws=np.array([0.15,0.20,0.25,0.30,0.35,0.40,0.45,0.50]); E=[];Q=[];Hh=[]
for w in ws:
    r=roots_h(w,'A3Rc')
    h=max(r) if r else np.nan
    Hh.append(h)
    E.append(2*w*w*h*h+Vr(h,'A3Rc') if r else np.nan); Q.append(4*w*h*h if r else np.nan)
E=np.array(E);Q=np.array(Q);Hh=np.array(Hh); dev=[]
for i,w in enumerate(ws):
    rr=abs(dVr(Hh[i],'A3Rc')-4*w*w*Hh[i]) if not np.isnan(Hh[i]) else np.nan
    if i==0 or np.isnan(E[i]) or np.isnan(E[i-1]):
        print(f"   {w:6.3f}  {Hh[i]:10.6f}  {E[i]:+11.6f}  {Q[i]:+10.6f}       --          --       {rr:.2e}")
    else:
        d=(E[i]-E[i-1])/(Q[i]-Q[i-1]); wm=0.5*(w+ws[i-1]); dev.append(abs(d/wm-1))
        print(f"   {w:6.3f}  {Hh[i]:10.6f}  {E[i]:+11.6f}  {Q[i]:+10.6f}  {d:+9.6f}  {d/wm:10.6f}      {rr:.2e}")
if dev: print(f"\n  dE/dQ / omega : worst deviation from 1 = {max(dev):.3e}")
print("\n  CONTROL -- V around the phase circle at fixed h = 1.3 (0 => the cycle is FREE):")
for which in ['A3','A3Rc']:
    vs=np.array([float(Vtot(1.3*np.exp(1j*t)*I2,which,0.0)) for t in np.linspace(0,2*np.pi,25)])
    print(f"    {which:5s}: V range over the circle = {vs.max()-vs.min():.6e}")
sys.stdout.flush()

# =================================================================================================
hdr("G1(b) — DOES IT STILL CONFINE?   E(d) for two pinned non-identity sources.  lam = 0")
# =================================================================================================
print("  1D chain, two sites pinned to a traceless-ward twist, interior relaxed.")
print("  LINEAR growth => string tension.  SATURATION => screened (Yukawa), not confining.\n")
Nc=36; dxc=0.6
def chain_E(d,which,Pv,iters=2500):
    P=np.tile(Pv,(Nc,1,1)).astype(complex)
    i0,i1=(Nc-d)//2,(Nc-d)//2+d
    src=Pv@np.diag([np.exp(1j*np.pi/2),np.exp(-1j*np.pi/2)])
    P[i0]=src; P[i1]=src
    def En(Q):
        g=(np.roll(Q,-1,0)-np.roll(Q,1,0))/(2*dxc)
        return float(np.sum(np.real(tr(mm(dag(g),g))))*dxc+np.sum(Vtot(Q,which,0.0))*dxc)
    step=5e-4
    for it in range(iters):
        g=-(np.roll(P,-1,0)-2*P+np.roll(P,1,0))/dxc**2
        e=1e-6; dv=np.zeros_like(P)
        for a in range(2):
            for b in range(2):
                Em=np.zeros((2,2),complex); Em[a,b]=1
                dv[...,a,b]=(Vtot(P+e*Em,which,0.0)-Vtot(P-e*Em,which,0.0))/(2*e)+1j*(Vtot(P+1j*e*Em,which,0.0)-Vtot(P-1j*e*Em,which,0.0))/(2*e)
        G=g+dv; G[i0]=0; G[i1]=0
        Pn=P-step*G
        if En(Pn)<En(P): P=Pn; step*=1.02
        else: step*=0.6
        if step<1e-11: break
    return En(P)-En(np.tile(Pv,(Nc,1,1)).astype(complex))
for which in ['A3Rc','A3']:
    _,Pv2=minimise(which,lam=0.0,starts=20); lo,hi=hs(Pv2)
    ds=[4,8,12,16,20]; es=[chain_E(d,which,Pv2) for d in ds]
    print(f"  {which}:  vacuum h=({lo:.4f},{hi:.4f})")
    print("      d     E(d)-E_vac      dE/dd")
    for i,d in enumerate(ds):
        sl="     --" if i==0 else f"{(es[i]-es[i-1])/(ds[i]-ds[i-1]):+8.5f}"
        print(f"   {d:4d}   {es[i]:+12.6f}   {sl}")
    head=(es[1]-es[0])/(ds[1]-ds[0]); tail=(es[-1]-es[-2])/(ds[-1]-ds[-2])
    verdict='LINEAR (tension)' if (abs(tail)>0.3*abs(head) and abs(tail)>1e-4) else 'SATURATING (screened)'
    print(f"      slope head {head:+.5f} -> tail {tail:+.5f}   ratio {tail/head if head else float('nan'):+.4f}  => {verdict}\n")
    sys.stdout.flush()
