# -*- coding: utf-8 -*-
"""A3R, second pass on the two gates that did not MEASURE anything.

G1(b) was INVALID: E(d) came out identical to 6 decimals at d = 4,8,12,16,20 for BOTH potentials
  (18.929116 and 16.636173). Identical rows = the catalogued tell. Cause: the accept-or-shrink step
  logic shrank below 1e-11 within ~30 iterations and the interior never relaxed, so E(d) was just two
  independent pinned-site costs, d-independent by construction. Redone with the ANALYTIC gradient of
  the forward-difference energy, L-BFGS-B, and the final |grad| REPORTED as proof of convergence.

G2's relative criterion divided by a near-zero scale: the initial data carried Q_N ~ 1e-8, so
  drift/|Q|max = 0.9875 was meaningless. Redone with data carrying a deliberate NET charge."""
import numpy as np, sys
np.random.seed(11)
from scipy.optimize import minimize as spmin
L="="*98
def hdr(s): print(L); print(s); print(L); sys.stdout.flush()
m2_0,bA,sgA,mu4 = 1.0,1.0,0.25,0.30
M2={'A3':m2_0,'A3Rc':m2_0-2*mu4,'amp':m2_0}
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
    Ai=np.linalg.inv(A+np.maximum(sq,1e-6)[...,None,None]*I2); t=np.real(tr(mm(Ai,P)))
    return np.where(sq>1e-9,mu*(2-cc*t),0.0)
V3_A3R=lambda P,mu=mu4: mu*(np.real(tr(mm(dag(P),P)))-0.5*np.abs(tr(P))**2)
def Vtot(P,which,lam=0.0):
    v=Vamp(P,M2[which],lam)
    if which=='A3': return v+V3_A3(P)
    if which=='A3Rc': return v+V3_A3R(P)
    return v
def dVloc(P,which,lam=0.0,e=1e-6):
    """per-site dV/dPsi*, vectorised over sites: V is local so a uniform shift IS the local derivative."""
    G=np.zeros_like(P)
    for a in range(2):
        for b in range(2):
            E=np.zeros((2,2),complex); E[a,b]=1
            G[...,a,b]=(Vtot(P+e*E,which,lam)-Vtot(P-e*E,which,lam))/(2*e) \
                    +1j*(Vtot(P+1j*e*E,which,lam)-Vtot(P-1j*e*E,which,lam))/(2*e)
    return G
vec2m=lambda x:(np.asarray(x)[:4]+1j*np.asarray(x)[4:]).reshape(2,2)
m2vec=lambda P: np.concatenate([np.real(P).ravel(),np.imag(P).ravel()])
def vac(which,lam=0.0,starts=40):
    f=lambda x: float(Vtot(vec2m(x),which,lam)); best=(1e99,None)
    for _ in range(starts):
        r=spmin(f,np.random.randn(8)*1.3,method='L-BFGS-B',options=dict(maxiter=5000))
        r=spmin(f,r.x,method='Nelder-Mead',options=dict(maxiter=5000,xatol=1e-11,fatol=1e-14))
        if r.fun<best[0]: best=(float(r.fun),vec2m(r.x))
    return best
hs=lambda P: tuple(float(x) for x in sorted(np.linalg.svd(P,compute_uv=False)))

# =================================================================================================
hdr("G1(b) REDONE — E(d) with a CONVERGED relaxation.  A3 is the control, same code path")
# =================================================================================================
Nc=64; dxc=0.5
def run_Ed(which,Pv,ds):
    nfree=Nc
    def unpack(x):
        P=x[:4*Nc].reshape(Nc,2,2)+1j*x[4*Nc:].reshape(Nc,2,2); return P
    def pack(P): return np.concatenate([np.real(P).ravel(),np.imag(P).ravel()])
    out=[]
    for d in ds:
        i0,i1=(Nc-d)//2,(Nc-d)//2+d
        src=Pv@np.diag([1j,-1j])                      # traceless-ward: Tr = 0
        pinned={0:Pv,Nc-1:Pv,i0:src,i1:src}
        P0=np.tile(Pv,(Nc,1,1)).astype(complex)
        for k,v in pinned.items(): P0[k]=v
        def apply_pins(P):
            for k,v in pinned.items(): P[k]=v
            return P
        def EG(x):
            P=apply_pins(unpack(x).copy())
            g=(P[1:]-P[:-1])/dxc
            E=float(np.sum(np.real(tr(mm(dag(g),g))))*dxc+np.sum(Vtot(P,which))*dxc)
            lapl=np.zeros_like(P); lapl[1:-1]=(P[2:]-2*P[1:-1]+P[:-2])/dxc**2
            G=(-lapl+dVloc(P,which))*dxc
            for k in pinned: G[k]=0
            return E,pack(G)
        r=spmin(lambda x: EG(x)[0],pack(P0),jac=lambda x: EG(x)[1],
                method='L-BFGS-B',options=dict(maxiter=60000,maxfun=60000,ftol=1e-16,gtol=1e-14))
        P=apply_pins(unpack(r.x).copy())
        g=(P[1:]-P[:-1])/dxc
        E=float(np.sum(np.real(tr(mm(dag(g),g))))*dxc+np.sum(Vtot(P,which))*dxc)
        Ev=float(np.sum(Vtot(np.tile(Pv,(Nc,1,1)).astype(complex),which))*dxc)
        gr=np.abs(EG(r.x)[1]).max()
        # correlation length probe: how far from a pin does the disturbance persist?
        dev=np.array([float(np.abs(P[k]-Pv).max()) for k in range(Nc)])
        out.append((d,E-Ev,gr,dev))
    return out
for which in ['A3Rc','A3']:
    _,Pv=vac(which,0.0,30)
    ds=[4,8,12,16,20,24,28]
    rows=run_Ed(which,Pv,ds)
    print(f"\n  {which}:  vacuum h={tuple(round(v,4) for v in hs(Pv))}")
    print("      d     E(d)-E_vac      dE/dd      final max|grad|  (converged if << 1)")
    for i,(d,E,gr,dev) in enumerate(rows):
        sl="      --" if i==0 else f"{(E-rows[i-1][1])/(d-rows[i-1][0]):+8.5f}"
        print(f"   {d:4d}   {E:+12.6f}   {sl}      {gr:.3e}")
    Es=[r[1] for r in rows]
    head=(Es[1]-Es[0])/(ds[1]-ds[0]); tail=(Es[-1]-Es[-2])/(ds[-1]-ds[-2])
    print(f"      slope head {head:+.6f} -> tail {tail:+.6f}")
    print(f"      total change over d = {ds[0]}..{ds[-1]}: {Es[-1]-Es[0]:+.6f}")
    verdict='LINEAR (string tension)' if abs(tail)>0.3*abs(head) and abs(tail)>1e-3 else 'SATURATING (screened)'
    print(f"      => {verdict}")
    dv=rows[-1][3]; i0=(Nc-ds[-1])//2
    prof=[f"{dv[i0+k]:.2e}" for k in range(0,ds[-1]+1,4)]
    print(f"      disturbance |Psi-Psi_vac| from one pin inward (step 4 sites): {' '.join(prof)}")
    sys.stdout.flush()

# =================================================================================================
hdr("G2 REDONE — Q_N drift with data carrying a DELIBERATE NET CHARGE")
# =================================================================================================
N=10; dx=0.7; w0=0.35
def force(P,which):
    lap=sum((np.roll(P,-1,a)-2*P+np.roll(P,1,a))/dx**2 for a in range(3))
    return lap-dVloc(P,which)
QN=lambda P,Pd: float(np.sum(np.imag(tr(mm(dag(P),Pd)))))*dx**3
_,Pv=vac('A3Rc',0.0,30)
base=np.tile(Pv,(N,N,N,1,1)).astype(complex)
pert=0.15*(np.random.randn(N,N,N,2,2)+1j*np.random.randn(N,N,N,2,2))
k=np.fft.fftfreq(N); M=(np.abs(k)[:,None,None]<0.25)&(np.abs(k)[None,:,None]<0.25)&(np.abs(k)[None,None,:]<0.25)
pert=np.fft.ifftn(np.fft.fftn(pert,axes=(0,1,2))*M[...,None,None],axes=(0,1,2))
P0=base+pert
V0=1j*w0*P0                      # a uniform rotor velocity => NET Q_N, by construction
print(f"  initial Q_N = {QN(P0,V0):+.6f}   (the denominator the earlier attempt lacked)\n")
print("  which   tau      steps     Q_N(0)        Q_N(end)      |dQ/Q|        mean dQ_N/dt")
for which in ['A3','A3Rc']:
    for tau,nst in [(0.004,1500),(0.002,3000)]:
        Pprev=P0-tau*V0+0.5*tau**2*force(P0,which); Pn=P0.copy(); q=[]
        for n in range(nst):
            Pnew=2*Pn-Pprev+tau**2*force(Pn,which)
            q.append(QN(Pn,(Pnew-Pprev)/(2*tau))); Pprev,Pn=Pn,Pnew
        q=np.array(q)
        rel=abs(q[-1]-q[0])/abs(q[0])
        print(f"  {which:5s} {tau:.3f}   {nst:5d}   {q[0]:+11.6f}   {q[-1]:+11.6f}   {rel:.4e}   {np.mean(np.diff(q))/tau:+.4e}")
        sys.stdout.flush()
print("\n  (A3's leak is a PROPERTY of the potential, so it must NOT shrink with tau;")
print("   A3R's residual is DISCRETISATION, so it must fall ~4x when tau halves.)")

# =================================================================================================
hdr("G6 FOLLOW-UP — does A3R LIFT the broken vacuum off det Psi = 0?   [the real price]")
# =================================================================================================
print("  At lam = 0.20 the free minimisation returned h1 = 0.1974, not 0.0000 as A3 and mu4=0 both do.")
print("  BREAK0's vacuum manifold is DEFINED by det Psi = 0, so a nonzero h1 would change the TOPOLOGY.")
print("  Test: is h1 > 0 robust, and does constraining det = 0 cost energy?\n")
print("   lam   which     V_min        h1        h2       det Psi     V(best) - V(det=0 forced)")
for lam in [0.20,0.25,0.30]:
    for which in ['A3Rc','A3','amp']:
        f,P=vac(which,lam,60); h1,h2=hs(P)
        # constrained: force det = 0 by restricting to Psi = U diag(0,h) V -- minimise over that family
        def fc(x):
            h=x[0]; th=x[1:]
            U=np.array([[np.cos(th[0]),-np.sin(th[0])],[np.sin(th[0]),np.cos(th[0])]],complex)
            Vm=np.array([[np.cos(th[1]),-np.sin(th[1])],[np.sin(th[1]),np.cos(th[1])]],complex)
            ph=np.exp(1j*th[2])
            return float(Vtot(ph*U@np.diag([0.0,h])@Vm,which,lam))
        bc=min(spmin(fc,np.array([1.3,r1,r2,r3]),method='Nelder-Mead',
                     options=dict(maxiter=8000,xatol=1e-11,fatol=1e-14)).fun
               for r1,r2,r3 in np.random.randn(25,3))
        print(f"  {lam:5.2f}  {which:5s} {f:+10.6f}  {h1:8.5f}  {h2:8.5f}  {np.linalg.det(P).real:+9.2e}   {f-bc:+.6f}")
    print()
    sys.stdout.flush()
