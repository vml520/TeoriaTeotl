# -*- coding: utf-8 -*-
# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   The closing 'pi_3 = Z+Z' line describes the mu^4 = 0 CONTROL manifold. The vacuum manifold
#   measured here for the present selector is S^1 x S^2, with pi_3 = Z and zero baryon density
#   pointwise (q1416c_degree.py).
# ================================================================================================
"""Q14.16 — does pi_3(M) = Z+Z survive when A3R's vacuum leaves det Psi = 0?
Gates fixed in Q1416_prereg.md before any number. mu4=0 is the control with a KNOWN answer
(it must reproduce BREAK0's dim 5)."""
import numpy as np, sys
np.random.seed(17)
from scipy.optimize import minimize as spmin
L="="*98
def hdr(s): print(L); print(s); print(L); sys.stdout.flush()

bA,sgA,mu4 = 1.0,0.25,0.30
M2={'A3':1.0,'A3R':1.0-2*mu4,'amp':1.0}          # A3R compensated, as applied
dg=lambda M: np.conj(np.swapaxes(M,-1,-2))
mm=lambda A,B: np.einsum('...ij,...jk->...ik',A,B)
tr=lambda A: np.trace(A,axis1=-2,axis2=-1); I2=np.eye(2)
S=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]

def Vamp(P,m2,lam):
    A=mm(P,dg(P)); A=0.5*(A+dg(A))
    T=np.real(tr(A)); D=np.clip(np.real(np.linalg.det(A)),0,None)
    return 0.5*m2*T-bA*(T*T-2*D)+sgA*(T**3-3*T*D)+lam*T*T
def V3_A3(P,mu=mu4):
    A=mm(P,dg(P)); A=0.5*(A+dg(A))
    T=np.real(tr(A)); D=np.clip(np.real(np.linalg.det(A)),0,None)
    sq=np.sqrt(D); cc=np.sqrt(np.clip(T+2*sq,1e-30,None))
    Ai=np.linalg.inv(A+np.maximum(sq,1e-6)[...,None,None]*I2)
    return np.where(sq>1e-9,mu*(2-cc*np.real(tr(mm(Ai,P)))),0.0)
V3R=lambda P,mu=mu4: mu*(np.real(tr(mm(dg(P),P)))-0.5*np.abs(tr(P))**2)
def V(P,w,lam):
    v=Vamp(P,M2[w],lam)
    if w=='A3':  return v+V3_A3(P)
    if w=='A3R': return v+V3R(P)
    return v
v2m=lambda x:(np.asarray(x,float)[:4]+1j*np.asarray(x,float)[4:]).reshape(2,2)
m2v=lambda P: np.concatenate([np.real(P).ravel(),np.imag(P).ravel()])

def vac(w,lam,starts=50,ret_all=False):
    f=lambda x: float(V(v2m(x),w,lam)); best=(1e99,None); allm=[]
    for _ in range(starts):
        r=spmin(f,np.random.randn(8)*1.3,method='L-BFGS-B',options=dict(maxiter=6000))
        r=spmin(f,r.x,method='Nelder-Mead',options=dict(maxiter=8000,xatol=1e-12,fatol=1e-15))
        allm.append((float(r.fun),v2m(r.x)))
        if r.fun<best[0]: best=(float(r.fun),v2m(r.x))
    return (best,allm) if ret_all else best
def hess(P0,w,lam,e=2e-4):
    f=lambda x: float(V(v2m(x),w,lam)); x0=m2v(P0); H=np.zeros((8,8))
    for i in range(8):
        for j in range(8):
            ei=np.eye(8)[i]*e; ej=np.eye(8)[j]*e
            H[i,j]=(f(x0+ei+ej)-f(x0+ei-ej)-f(x0-ei+ej)+f(x0-ei-ej))/(4*e*e)
    return 0.5*(H+H.T)
sv=lambda P: tuple(float(x) for x in sorted(np.linalg.svd(P,compute_uv=False)))

# =================================================================================================
hdr("G1 — DIMENSION OF THE VACUUM MANIFOLD (Hessian zero modes).  mu4=0 = CONTROL, must give 5")
# =================================================================================================
print("  PRE-COMMITTED: A3R@0.20 -> 3 · A3R@0 -> 1 · amp@0.20 -> 5 · A3@0.20 -> 5\n")
print("  case              V_min      h1       h2      det Psi     zero modes   gapped scale")
cases=[('A3R',0.20),('A3R',0.00),('amp',0.20),('A3',0.20)]
store={}
for w,lam in cases:
    f,P0=vac(w,lam,40); H=hess(P0,w,lam); ev=np.linalg.eigvalsh(H); sc=np.abs(ev).max()
    nz=int((np.abs(ev)<1e-5*sc).sum()); h1,h2=sv(P0); d=complex(np.linalg.det(P0))
    store[(w,lam)]=(f,P0,H,ev,nz)
    print(f"  {w:4s} lam={lam:4.2f} {f:+9.5f}  {h1:7.5f}  {h2:7.5f}  {abs(d):9.3e}      {nz}          {sc:8.4f}")
    print(f"       eig = {np.array2string(ev,precision=5,suppress_small=True)}")
    sys.stdout.flush()

# =================================================================================================
hdr("G2 — THE SYMMETRY GROUP, MEASURED.  which transformations leave V invariant?")
# =================================================================================================
def resid(fn,w,lam,n=3000):
    m=0.0
    for _ in range(n):
        P=np.random.randn(2,2)+1j*np.random.randn(2,2)
        m=max(m,abs(float(V(fn(P),w,lam))-float(V(P,w,lam))))
    return m
U1=np.array([[np.cos(.4),-np.sin(.4)],[np.sin(.4),np.cos(.4)]],complex)   # SU(2) elt
U2=np.diag([np.exp(0.8j),np.exp(-0.8j)])
Ug=np.linalg.qr(np.random.randn(2,2)+1j*np.random.randn(2,2))[0]
T={"conjugation  Psi -> U Psi U^dag   (U real rot)": lambda P: U1@P@dg(U1),
   "conjugation  Psi -> U Psi U^dag   (U diag)    ": lambda P: U2@P@dg(U2),
   "conjugation  Psi -> U Psi U^dag   (U generic) ": lambda P: Ug@P@dg(Ug),
   "overall phase Psi -> e^{i a} Psi               ": lambda P: np.exp(0.9j)*P,
   "LEFT only    Psi -> U Psi                      ": lambda P: Ug@P,
   "RIGHT only   Psi -> Psi U                      ": lambda P: P@Ug,
   "independent  Psi -> U_L Psi U_R                ": lambda P: U1@P@U2}
for w in ['A3R','amp']:
    print(f"\n  --- {w} (lam = 0.20) ---")
    for k,fn in T.items():
        r=resid(fn,w,0.20); print(f"    {k}  max|dV| = {r:.3e}   {'INVARIANT' if r<1e-12 else 'BROKEN'}")
    sys.stdout.flush()

# =================================================================================================
hdr("G3 — IS THE VACUUM MANIFOLD A SINGLE G-ORBIT?   G = {e^{i a} U (.) U^dag}")
# =================================================================================================
def gdist(Pa,Pb):
    """min over (alpha, U in SU(2)) of || e^{i a} U Pa U^dag - Pb ||  (relative)"""
    def f(p):
        a=p[0]; n=p[1:4]; th=np.linalg.norm(n)
        U=np.cos(th)*I2+1j*(np.sin(th)/th)*sum(n[i]*S[i] for i in range(3)) if th>1e-12 else I2+0j
        return np.linalg.norm(np.exp(1j*a)*U@Pa@dg(U)-Pb)/max(np.linalg.norm(Pb),1e-12)
    best=1e99
    for _ in range(40):
        r=spmin(f,np.concatenate([[np.random.uniform(0,2*np.pi)],np.random.randn(3)*0.8]),
                method='Nelder-Mead',options=dict(maxiter=6000,xatol=1e-12,fatol=1e-14))
        best=min(best,float(r.fun))
    return best
for w,lam in [('A3R',0.20),('amp',0.20)]:
    (f0,P0),allm=vac(w,lam,30,ret_all=True)
    reps=[P for f,P in allm if abs(f-f0)<1e-7][:7]
    print(f"\n  --- {w} lam={lam:.2f} : {len(reps)} independent minima at V_min = {f0:+.6f} ---")
    ds=[gdist(reps[0],reps[k]) for k in range(1,len(reps))]
    for k,d in enumerate(ds,1):
        print(f"    G-distance(min_0, min_{k}) = {d:.3e}   {'SAME ORBIT' if d<1e-5 else 'DISTINCT'}")
    print(f"    worst = {max(ds):.3e}  => {'SINGLE ORBIT' if max(ds)<1e-5 else 'NOT a single orbit'}")
    sys.stdout.flush()

# =================================================================================================
hdr("G4 — ORBIT DIMENSION FROM THE LIE ALGEBRA (independent of G1's Hessian)")
# =================================================================================================
print("  tangent directions generated by G at Psi0:  i[T_k, Psi0] (k=1,2,3) and i*Psi0.")
print("  rank of that set = orbit dimension.  MUST equal G1's zero-mode count.\n")
for w,lam in cases:
    P0=store[(w,lam)][1]
    gens=[1j*(S[k]@P0-P0@S[k]) for k in range(3)]+[1j*P0]
    Mx=np.array([m2v(g) for g in gens])
    s=np.linalg.svd(Mx,compute_uv=False)
    rk=int((s>1e-8*max(s[0],1e-30)).sum())
    print(f"  {w:4s} lam={lam:4.2f}  singular values {np.array2string(s,precision=4,suppress_small=True)}"
          f"  rank={rk}   G1 said {store[(w,lam)][4]}   {'AGREE' if rk==store[(w,lam)][4] else 'DISAGREE <-- branch (e)'}")
sys.stdout.flush()

# =================================================================================================
hdr("G5 — IS det Psi = 0 EXCLUDED ACROSS THE WHOLE ORBIT (not just the representative)?")
# =================================================================================================
for w,lam in [('A3R',0.20),('amp',0.20)]:
    P0=store[(w,lam)][1]; dets=[]
    for _ in range(4000):
        a=np.random.uniform(0,2*np.pi); n=np.random.randn(3); n/=np.linalg.norm(n)
        th=np.random.uniform(0,np.pi)
        U=np.cos(th)*I2+1j*np.sin(th)*sum(n[i]*S[i] for i in range(3))
        dets.append(abs(complex(np.linalg.det(np.exp(1j*a)*U@P0@dg(U)))))
    dets=np.array(dets)
    print(f"  {w:4s} lam={lam:.2f}: |det Psi| over 4000 orbit points  min={dets.min():.6e}  "
          f"max={dets.max():.6e}  spread={dets.ptp():.3e}")
    print(f"        => det {'BOUNDED AWAY FROM 0 (BREAK0 locus is NOT in the manifold)' if dets.min()>1e-3 else 'REACHES 0'}")
sys.stdout.flush()

# =================================================================================================
hdr("G6 — WHAT IS THE MANIFOLD, AND WHAT IS pi_3?")
# =================================================================================================
P0=store[('A3R',0.20)][1]
w_,v_=np.linalg.eig(P0)
print(f"  A3R vacuum: eigenvalues {np.array2string(w_,precision=5)}")
print(f"              |eig| = {np.abs(w_).round(5)}   singular values = {np.round(sv(P0),5)}")
nrm=np.linalg.norm(P0@dg(P0)-dg(P0)@P0)
print(f"              normality ||[Psi,Psi^dag]|| = {nrm:.3e}  ({'NORMAL' if nrm<1e-6 else 'not normal'})")
print(f"  stabiliser dim = dim G - orbit dim = 4 - {store[('A3R',0.20)][4]} = {4-store[('A3R',0.20)][4]}")
Pc=store[('amp',0.20)][1]
print(f"\n  CONTROL amp vacuum: singular values {np.round(sv(Pc),5)}  rank = "
      f"{int((np.array(sv(Pc))>1e-6).sum())}  => {'RANK-1 (BREAK0)' if sv(Pc)[0]<1e-6 else 'rank 2'}")
print(f"  BREAK0's manifold {{det=0, Tr=h*^2}} = rank-1 of fixed norm = (S^3 x S^3)/S^1, dim 5,")
print(f"  an S^3-bundle over S^2  =>  pi_3 = Z (fibre) + Z (Hopf base) = Z+Z   [Q146]")
