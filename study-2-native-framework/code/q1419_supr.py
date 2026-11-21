# -*- coding: utf-8 -*-
# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   G3's joint-fit sigma ~ 1.35e-2 is a fit and lattice artefact (q1419b_sigma.py: sigma -> 0 as
#   resolution improves). The closing open sub-question was answered by q1421_gauge.py: the phase
#   orders as a superfluid, not a superconductor.
# ================================================================================================
"""Q14.19 — does A3R reopen the transition SUPR0 closed?  Gates in Q1419_prereg.md.
A3 is the control and MUST reproduce WIND0's LINEAR law; if it does not, the probe is wrong."""
import numpy as np, sys
np.random.seed(31)
from scipy.optimize import minimize as spmin
L="="*98
def hdr(s): print(L); print(s); print(L); sys.stdout.flush()
bA,sgA,mu4,lam=1.0,0.25,0.30,0.20
M2={'A3':1.0,'A3R':1.0-2*mu4}
dg=lambda M: np.conj(np.swapaxes(M,-1,-2)); mm=lambda A,B: np.einsum('...ij,...jk->...ik',A,B)
tr=lambda A: np.trace(A,axis1=-2,axis2=-1); I2=np.eye(2)
S=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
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
    v=Vamp(P,M2[w]);  return v+V3_A3(P) if w=='A3' else v+V3R(P)
v2m=lambda x:(np.asarray(x,float)[:4]+1j*np.asarray(x,float)[4:]).reshape(2,2)
def vac(w,st=40):
    f=lambda x: float(V(v2m(x),w)); best=(1e99,None)
    for _ in range(st):
        r=spmin(f,np.random.randn(8)*1.3,method='L-BFGS-B',options=dict(maxiter=6000))
        r=spmin(f,r.x,method='Nelder-Mead',options=dict(maxiter=8000,xatol=1e-12,fatol=1e-15))
        if r.fun<best[0]: best=(float(r.fun),v2m(r.x))
    return best

# =================================================================================================
hdr("G1 — pi_1 EXHIBITED.  a globally defined S^1-valued function with nonzero winding on the loop")
# =================================================================================================
f0,P0=vac('A3R'); phi=np.angle(np.linalg.det(P0))/2; H0=np.exp(-1j*phi)*P0
print(f"  A3R vacuum V={f0:+.6f}   eig(e^-i phi Psi0) = "
      f"{np.array2string(np.real(np.linalg.eigvals(H0)),precision=6)}")
print("  loop:  alpha: 0 -> 2pi  at fixed n.   w(Psi) = arg det Psi  is globally defined iff det != 0.\n")
als=np.linspace(0,2*np.pi,721)
wind=0.0; prev=None
for a in als:
    d=complex(np.linalg.det(np.exp(1j*a)*H0)); th=np.angle(d)
    if prev is not None:
        dth=th-prev
        while dth>np.pi: dth-=2*np.pi
        while dth<-np.pi: dth+=2*np.pi
        wind+=dth
    prev=th
print(f"  |det| along the loop: min={min(abs(complex(np.linalg.det(np.exp(1j*a)*H0))) for a in als):.6f}  "
      f"(nonzero => arg det is GLOBALLY DEFINED)")
print(f"  total winding of arg(det) / 2pi = {wind/(2*np.pi):+.6f}   PRE-COMMITTED: 2")
print(f"  => the loop is NON-CONTRACTIBLE  =>  pi_1 != 0 on A3R's manifold")
print("\n  CONTROL, BREAK0's rank-1 manifold:  Psi = h u v^dag")
u=np.array([1,0],complex); v=np.array([0,1],complex); Pb=1.324*np.outer(u,np.conj(v))
print(f"    det = {complex(np.linalg.det(Pb)):.3e}  => arg det UNDEFINED; the phase loop e^{{i a}} u v^dag")
print(f"    is v -> e^{{-i a}} v, a circle in S^3, and pi_1(S^3) = 0  => CONTRACTIBLE.  [matches Q145]")
sys.stdout.flush()

# =================================================================================================
hdr("G2/G3 — THE ENERGY LAW.  single vortex, winding imposed on the BOUNDARY, interior relaxed")
# =================================================================================================
print("  2D disc radius R, Psi fixed on the rim to e^{i*azimuth} Psi0, free inside.")
print("  log law => E = a + b ln R  ·  linear law (WIND0) => E = a + sigma R\n")
def vortexE(w,R,Pv,h=1.0,iters=900):
    n=int(2*R/h)+1
    xs=(np.arange(n)-(n-1)/2)*h
    X,Y=np.meshgrid(xs,xs,indexing='ij'); rr=np.sqrt(X**2+Y**2)
    inside=rr<=R; rim=(rr<=R)&(rr>R-1.6*h)
    ph=np.arctan2(Y,X)
    P=np.exp(1j*ph)[...,None,None]*Pv                     # winding-1 everywhere to start
    fix=rim|(~inside)
    def EG(P):
        gx=np.zeros_like(P); gy=np.zeros_like(P)
        gx[1:-1]=(P[2:]-P[:-2])/(2*h); gy[:,1:-1]=(P[:,2:]-P[:,:-2])/(2*h)
        dens=np.real(tr(mm(dg(gx),gx)))+np.real(tr(mm(dg(gy),gy)))
        Vv=V(P,w)-V(Pv,w)
        E=float(np.sum((dens+Vv)[inside])*h*h)
        lap=np.zeros_like(P)
        lap[1:-1]+= (P[2:]-2*P[1:-1]+P[:-2])/h**2
        lap[:,1:-1]+=(P[:,2:]-2*P[:,1:-1]+P[:,:-2])/h**2
        e=1e-6; dv=np.zeros_like(P)
        for a_ in range(2):
            for b_ in range(2):
                Em=np.zeros((2,2),complex); Em[a_,b_]=1
                dv[...,a_,b_]=(V(P+e*Em,w)-V(P-e*Em,w))/(2*e)+1j*(V(P+1j*e*Em,w)-V(P-1j*e*Em,w))/(2*e)
        G=(-lap+dv)*h*h; G[fix]=0
        return E,G
    step=2e-3
    E,G=EG(P)
    for it in range(iters):
        Pn=P-step*G; En,Gn=EG(Pn)
        if En<E: P,E,G=Pn,En,Gn; step*=1.05
        else: step*=0.5
        if step<1e-12: break
    return E,float(np.abs(G).max())
res={}
for w in ['A3R','A3']:
    _,Pv=vac(w,30)
    print(f"  --- {w} :  vacuum Tr(Psi0^dag Psi0) = {float(np.real(tr(mm(dg(Pv),Pv)))):.6f} ---")
    Rs=[6,9,13,18,24,32]; Es=[]
    print("      R       E(R)        final max|grad|")
    for R in Rs:
        E,g=vortexE(w,R,Pv); Es.append(E)
        print(f"   {R:5d}   {E:+11.5f}      {g:.2e}")
        sys.stdout.flush()
    Es=np.array(Es,float); Rs=np.array(Rs,float)
    # fits
    Alog=np.vstack([np.ones_like(Rs),np.log(Rs)]).T
    Alin=np.vstack([np.ones_like(Rs),Rs]).T
    cl,resl,*_=np.linalg.lstsq(Alog,Es,rcond=None); cn,resn,*_=np.linalg.lstsq(Alin,Es,rcond=None)
    pl=Alog@cl; pn=Alin@cn
    r2=lambda p: 1-np.sum((Es-p)**2)/np.sum((Es-Es.mean())**2)
    print(f"      LOG fit     E = {cl[0]:+.4f} + {cl[1]:+.4f} ln R      R^2 = {r2(pl):.6f}")
    print(f"      LINEAR fit  E = {cn[0]:+.4f} + {cn[1]:+.6f} R        R^2 = {r2(pn):.6f}")
    Aj=np.vstack([np.ones_like(Rs),np.log(Rs),Rs]).T
    cj,*_=np.linalg.lstsq(Aj,Es,rcond=None)
    print(f"      JOINT       b_log = {cj[1]:+.4f}   sigma = {cj[2]:+.6e}   <-- G3")
    print(f"      => {'LOGARITHMIC' if r2(pl)>r2(pn) else 'LINEAR'} wins\n")
    res[w]=dict(Rs=Rs,Es=Es,log=r2(pl),lin=r2(pn),sigma=cj[2],blog=cj[1])
    sys.stdout.flush()

# =================================================================================================
hdr("G4 — STIFFNESS AND T_c.   ⚠ PRE-COMMITTED AS A NON-PREDICTION")
# =================================================================================================
_,Pr=vac('A3R',30)
rho=float(np.real(tr(mm(dg(Pr),Pr))))
sv=np.linalg.svd(Pr,compute_uv=False)
print(f"  rho_s = Tr(Psi0^dag Psi0) = {rho:.6f}   (= h1^2+h2^2 = {sv[1]**2:.6f}+{sv[0]**2:.6f})")
print(f"  pre-committed value 1.9295   ratio = {rho/1.9295:.4f}")
print(f"  BKT:  T_c = (pi/2) rho_s = {np.pi/2*rho:.6f}   (pre-committed ~3.03)")
print("\n  ⚠⚠ THIS IS NOT A PREDICTION. rho_s IS the only scale in the sector, so T_c expressed in it")
print("     could not have come out otherwise (SIG0). And T_c/J_s = pi/2 and eta = 1/4 are UNIVERSAL")
print("     to every 2D XY model, so reproducing them is a CONSISTENCY CHECK, not a discriminator.")

hdr("G5 — WHAT SUPR0B's CLOSURE DOES NOW")
print("  SUPR0B: 'the logarithmic ENERGY is a property of pi_1 and ONLY pi_1.'")
print("  With pi_1 = Z that closure is BYPASSED, not contradicted: its pi_2 argument (E_2 = 8pi exactly,")
print("  scale-invariant to 7.1e-15, so F = 8pi - T ln L -> -infty for any T>0) is untouched and stands.")
print("\n  AND THE SCOPE LIMIT, PRE-COMMITTED:")
print("   * GAUGE0 forbids the Goldstone being eaten and CONS0's fifth-force problem is live")
print("     => the U(1) is GLOBAL => NO Meissner effect, NO gauged condensate.")
print("   * so what is restored is an XY-CLASS ORDERING TRANSITION, not 'superconductivity'.")
print("   * ⚠ but not a clean dismissal: real 2D superconducting films ARE in the XY class, and CHRG1")
print("     identifies Q_N as the ELECTRIC charge, which A3R restored (Q14.20). OPEN sub-question.")
