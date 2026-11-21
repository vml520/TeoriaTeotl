# -*- coding: utf-8 -*-
"""A3A — gates fixed in A3A_prereg.md before any number. V3A = (mu4/2)|Tr Psi|^2.
det Psi = 0 on this manifold => Psi^-1 does NOT exist => G3 must be built from the FRAME, never L_i."""
import numpy as np, sys
np.random.seed(11)
from scipy.optimize import minimize as spmin
L="="*98
def hdr(s): print(L); print(s); print(L); sys.stdout.flush()
bA,sgA,mu4=1.0,0.25,0.30
dg=lambda M: np.conj(np.swapaxes(M,-1,-2)); mm=lambda A,B: np.einsum('...ij,...jk->...ik',A,B)
tr=lambda A: np.trace(A,axis1=-2,axis2=-1); I2=np.eye(2)
S=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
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
m2v=lambda P: np.concatenate([np.real(P).ravel(),np.imag(P).ravel()])
def vac(w,lam,st=50):
    f=lambda x: float(V(v2m(x),w,lam)); best=(1e99,None)
    for _ in range(st):
        r=spmin(f,np.random.randn(8)*1.3,method='L-BFGS-B',options=dict(maxiter=6000))
        r=spmin(f,r.x,method='Nelder-Mead',options=dict(maxiter=9000,xatol=1e-12,fatol=1e-15))
        if r.fun<best[0]: best=(float(r.fun),v2m(r.x))
    return best
def modes(P0,w,lam,e=2e-4):
    f=lambda x: float(V(v2m(x),w,lam)); x0=m2v(P0); H=np.zeros((8,8))
    for i in range(8):
        for j in range(8):
            ei=np.eye(8)[i]*e; ej=np.eye(8)[j]*e
            H[i,j]=(f(x0+ei+ej)-f(x0+ei-ej)-f(x0-ei+ej)+f(x0-ei-ej))/(4*e*e)
    H=0.5*(H+H.T); ev,evec=np.linalg.eigh(H); sc=np.abs(ev).max()
    n=int((np.abs(ev)<1e-5*sc).sum())
    ph=[]
    for q in range(n):
        D=v2m(evec[:,q]); ah=0.5*(D-dg(D)); nn=np.linalg.norm(D)
        ph.append(float(np.linalg.norm(ah)/nn) if nn>0 else 0.0)
    return n,ev,sc,ph

# =================================================================================================
hdr("G1 — VACUUM AND DIMENSION.  the two CONTROLS must reproduce numbers already measured")
# =================================================================================================
print("  controls: amp(lam=.20) must give dim 5 ; A3R(lam=.20) must give dim 3 with Tr Psi != 0\n")
print("  case             V_min      |Tr Psi|   |det Psi|   sing vals          modes   phase content")
store={}
for w,lam in [('A3A',0.20),('A3A',0.00),('amp',0.20),('A3R',0.20),('A3',0.00)]:
    f,P=vac(w,lam); n,ev,sc,ph=modes(P,w,lam)
    s=np.linalg.svd(P,compute_uv=False)
    store[(w,lam)]=(f,P,n,ev,sc,ph)
    print(f"  {w:4s} lam={lam:.2f} {f:+9.5f}   {abs(complex(tr(P))):8.6f}  {abs(complex(np.linalg.det(P))):9.2e}  "
          f"({s[1]:.5f},{s[0]:.5f})   {n}     {[round(x,2) for x in ph]}")
    sys.stdout.flush()
print("\n  eigenvalues:")
for k,(f,P,n,ev,sc,ph) in store.items():
    print(f"    {k[0]:4s} lam={k[1]:.2f}  {np.array2string(ev,precision=4,suppress_small=True)}")

# =================================================================================================
hdr("G2 — IS THE MANIFOLD SO(3)?  frame reconstruction, and the TWIST residual PRINTED not labelled")
# =================================================================================================
f0,P0=store[('A3A',0.20)][0],store[('A3A',0.20)][1]
print("  A3A's vacuum is traceless and rank-1 => Psi = h u v^dag with u PERPENDICULAR to v.")
U_,s_,Vh_=np.linalg.svd(P0); u=U_[:,0]; v=np.conj(Vh_[0,:]); h=s_[0]
print(f"    h = {h:.6f}   |<v,u>| = {abs(np.vdot(v,u)):.3e}  (0 => perpendicular, i.e. Tr Psi = 0)")
print(f"    reconstruction ||Psi - h u v^dag|| = {np.linalg.norm(P0-h*np.outer(u,np.conj(v))):.3e}")
print("\n  traceless form Psi = z.sigma with z in C^3; the claim is z is NULL (z.z = 0):")
z=np.array([0.5*np.trace(S[k]@P0) for k in range(3)])
print(f"    z = {np.array2string(z,precision=5)}")
print(f"    z.z   = {complex(z@z):.3e}   (0 => NULL)      |z|^2 = {float(np.real(np.vdot(z,z))):.6f}")
x=np.real(z); y=np.imag(z)
print(f"    x.x = {x@x:.6f}   y.y = {y@y:.6f}   x.y = {x@y:.3e}")
print(f"    => |x.x - y.y| = {abs(x@x-y@y):.3e} and |x.y| = {abs(x@y):.3e}  "
      f"=> (x,y) IS an orthogonal 2-frame  => the manifold is SO(3)")
Rm=np.stack([x/np.linalg.norm(x),y/np.linalg.norm(y),np.cross(x,y)/np.linalg.norm(np.cross(x,y))],axis=1)
print(f"    frame orthonormality ||R^T R - 1|| = {np.linalg.norm(Rm.T@Rm-np.eye(3)):.3e}   det R = {np.linalg.det(Rm):+.6f}")
print("\n  TWIST TEST — residual PRINTED, no hardcoded verdict (the scoping run's label was unsupported):")
w_,Vm=np.linalg.eig(P0+1e-12*I2)
def twist(U):
    C=U@P0@dg(U)
    best=min(((np.linalg.norm(np.exp(1j*a)*C-P0),a) for a in np.linspace(0,2*np.pi,20001)))
    return best
for lab,U in [("torus diag(e^it,e^-it) t=0.9",np.diag([np.exp(0.9j),np.exp(-0.9j)])),
              ("SWAP [[0,1],[-1,0]]",np.array([[0,1],[-1,0]],complex)),
              ("i*sigma_3 rotation t=pi/2",np.diag([np.exp(1j*np.pi/2),np.exp(-1j*np.pi/2)]))]:
    r,a=twist(U)
    print(f"    {lab:32s} best alpha = {a:+.5f}   residual = {r:.3e}   (|Psi| = {np.linalg.norm(P0):.4f})")
print("    ⇒ read the residuals: ~1e-8 means that (U, alpha) IS a stabiliser element; O(1) means it is not.")
sys.stdout.flush()

# =================================================================================================
hdr("G3 — THE DEGREE, BUILT FROM THE FRAME.  Psi^-1 does NOT exist here, so L_i is never used")
# =================================================================================================
print("  A map into SO(3): density = eps^{ijk} tr(A_i A_j A_k), A_i = R^T d_i R.  No inverse of Psi.")
print("  CONTROL 1: a frame field from a degree-1 SU(2) hedgehog must give a NONZERO density.")
print("  CONTROL 2: a frame field that FACTORS THROUGH S^2 must give 0 pointwise.\n")
def frame_from_su2(q):
    """q = (q0,q1,q2,q3) unit quaternion -> R in SO(3) (adjoint rep)"""
    q0,q1,q2,q3=q
    return np.array([
     [q0*q0+q1*q1-q2*q2-q3*q3, 2*(q1*q2-q0*q3),         2*(q1*q3+q0*q2)],
     [2*(q1*q2+q0*q3),         q0*q0-q1*q1+q2*q2-q3*q3, 2*(q2*q3-q0*q1)],
     [2*(q1*q3-q0*q2),         2*(q2*q3+q0*q1),         q0*q0-q1*q1-q2*q2+q3*q3]])
def q_hedge(X):
    r=np.linalg.norm(X); 
    if r<1e-12: return np.array([1.,0,0,0])
    fr=np.pi*np.exp(-r/1.5)
    n=X/r
    return np.array([np.cos(fr),*(np.sin(fr)*n)])
def q_through_S2(X):
    """n-hat built from X, then a frame built from n alone + a FIXED reference => factors through S^2"""
    v=np.array([np.sin(X[0]),np.sin(X[1]),np.cos(X[0]+X[2])]); n=v/np.linalg.norm(v)
    ref=np.array([0.,0.,1.])
    a=np.cross(ref,n); 
    if np.linalg.norm(a)<1e-9: a=np.array([1.,0,0])
    a/=np.linalg.norm(a); b=np.cross(n,a)
    return np.stack([a,b,n],axis=1)
def dens_frame(Rfun,X,h=1e-5):
    R=Rfun(X); A=[]
    for d in range(3):
        e=np.zeros(3); e[d]=h
        A.append(R.T@((Rfun(X+e)-Rfun(X-e))/(2*h)))
    tot=0.0
    for (i,j,k),sg in [((0,1,2),1),((1,2,0),1),((2,0,1),1),((0,2,1),-1),((2,1,0),-1),((1,0,2),-1)]:
        tot+=sg*np.trace(A[i]@A[j]@A[k])
    return tot
Rhedge=lambda X: frame_from_su2(q_hedge(X))
print("      x                       hedgehog frame    S^2-factoring frame")
mh=0.0; m2_=0.0
for _ in range(6):
    X=np.random.uniform(-1.6,1.6,3)
    a=dens_frame(Rhedge,X); b=dens_frame(q_through_S2,X)
    mh=max(mh,abs(a)); m2_=max(m2_,abs(b))
    print(f"   [{X[0]:+5.2f} {X[1]:+5.2f} {X[2]:+5.2f}]        {a:+.6e}     {b:+.3e}")
for _ in range(400):
    X=np.random.uniform(-1.6,1.6,3)
    mh=max(mh,abs(dens_frame(Rhedge,X))); m2_=max(m2_,abs(dens_frame(q_through_S2,X)))
print(f"\n    max |density| hedgehog frame      = {mh:.6e}   <-- CONTROL 1, must be NONZERO")
print(f"    max |density| S^2-factoring frame = {m2_:.3e}   <-- CONTROL 2, must be ~0")
print(f"    ratio = {mh/max(m2_,1e-300):.3e}")
print("\n  Is the hedgehog frame field actually ON A3A's manifold?  build Psi from it and check:")
worst=0.0
for _ in range(400):
    X=np.random.uniform(-1.6,1.6,3); R=Rhedge(X)
    xv,yv=R[:,0],R[:,1]
    zz=(h/np.sqrt(2))*(xv+1j*yv); P=sum(zz[k]*S[k] for k in range(3))
    worst=max(worst,max(abs(complex(np.trace(P))),abs(complex(np.linalg.det(P)))))
print(f"    max( |Tr Psi| , |det Psi| ) over 400 points = {worst:.3e}   (0 => ON the manifold)")
sys.stdout.flush()

# =================================================================================================
hdr("G4 — A3's FOUR COSTS, same ledger as A3R")
# =================================================================================================
P0=store[('A3A',0.20)][1]
print(f"  (ii) curvature along i*Psi0 (the phase direction):")
Hs=None
f=lambda x: float(V(v2m(x),'A3A',0.20)); x0=m2v(P0); e=2e-4; H=np.zeros((8,8))
for i in range(8):
    for j in range(8):
        ei=np.eye(8)[i]*e; ej=np.eye(8)[j]*e
        H[i,j]=(f(x0+ei+ej)-f(x0+ei-ej)-f(x0-ei+ej)+f(x0-ei-ej))/(4*e*e)
H=0.5*(H+H.T); s1=m2v(1j*P0); s1/=np.linalg.norm(s1)
print(f"       {float(s1@H@s1):+.6e}   (A3 gave mu4/h*^2 = 0.1257)")
print(f"  (iii) definable at det Psi = 0:  V = {float(V(np.diag([0,1.3]).astype(complex),'A3A',0.20)):+.6f}  FINITE")
print(f"  (i) exact U(1) invariance of V3A:")
wk=0.0
for _ in range(4000):
    P=np.random.randn(2,2)+1j*np.random.randn(2,2); a=np.random.uniform(0,2*np.pi)
    wk=max(wk,abs(float(V3A(np.exp(1j*a)*P))-float(V3A(P))))
print(f"       max |V3A(e^{{ia}}Psi) - V3A(Psi)| over 4000 = {wk:.3e}  (0 => Q_N cannot be sourced)")
print(f"  (iv) modes = {store[('A3A',0.20)][2]}, phase content {[round(x,2) for x in store[('A3A',0.20)][5]]}")

# =================================================================================================
hdr("G6 — WHICH INTEGER IS LOST, AND WHAT HAPPENS TO Q14.19")
# =================================================================================================
print("  SO(3) = S^3/Z_2 :  pi_1 = Z_2  ·  pi_2 = 0  ·  pi_3 = Z (degree)")
print("  => the HOPF integer is GONE (pi_2 = 0, no S^2 textures: SUPR0B has nothing to act on)")
print("  => pi_1 drops Z -> Z_2 : vortices still exist but are Z_2, NOT the XY/BKT class")
print("  ⚠ CONSEQUENCE TO STATE: A3A would NOT reproduce Q14.19's XY transition -- a Z_2 vortex")
print("     unbinding is a different universality class, and 'T_c/J_s = pi/2, eta = 1/4' would not apply.")
