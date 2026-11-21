# -*- coding: utf-8 -*-
# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   G1's FAIL is a rounding artefact of an absolute positivity test (minimum eigenvalue ~ -7.7e-17);
#   q1415c_rp_fix.py redoes it with a relative test and passes.
# ================================================================================================
"""Q14.15(b) + Q14.3 — does reflection positivity replace A6(iii), and does it constrain E_4?
Prereg Q1415b_Q143_prereg.md.
"""
import numpy as np, itertools, math
np.set_printoptions(linewidth=150)
L_="="*98
def hdr(s): print(L_); print(s); print(L_)
tau=1.0          # tau_0 = 1 units throughout
M=2*np.pi        # TFT's own mass: mu = E_0 tau_0/hbar = 2 pi  (A1 + SIG0) => mu^2 = 39.4784
print(f"  units: tau_0 = 1,  TFT's own mass mu = 2 pi  =>  mu^2 = {M**2:.4f}")

# ─────────────────────────────────────────────────────────────── G1
hdr("G1 — THE OS CHAIN ON TFT's OWN LATTICE: T positive, and -ln(T)/tau_0 = the dispersion")
def transfer_gaussian(om2, nphi=301, phimax=6.0):
    """Euclidean nearest-neighbour Gaussian chain: S = sum_n [ (phi_{n+1}-phi_n)^2/(2 tau)
       + tau om2 phi_n^2 / 2 ].  T(phi,phi') = exp(-(phi-phi')^2/(2 tau) - tau om2 (phi^2+phi'^2)/4)."""
    ph=np.linspace(-phimax,phimax,nphi); d=ph[1]-ph[0]
    A,B=np.meshgrid(ph,ph,indexing='ij')
    T=np.exp(-(A-B)**2/(2*tau) - tau*om2*(A**2+B**2)/4.0)*d
    return (T+T.T)/2
print(f"  {'k':>6s} {'M^2+k^2':>10s} {'T symmetric':>13s} {'min eig':>12s} {'-ln(l1/l0)/tau':>16s} {'arcsinh form':>14s} {'rel err':>10s}")
G1=True
for k in (0.0,0.3,0.7,1.2):
    om2=M**2+k**2
    T=transfer_gaussian(om2)
    ev=np.linalg.eigvalsh(T)[::-1]
    Emeas=-math.log(ev[1]/ev[0])/tau
    Eexact=2/tau*math.asinh(tau*math.sqrt(om2)/2)
    sym=np.abs(T-T.T).max()
    rel=abs(Emeas/Eexact-1)
    print(f"  {k:6.2f} {om2:10.4f} {sym:13.2e} {ev.min():12.3e} {Emeas:16.8f} {Eexact:14.8f} {rel:10.2e}")
    G1 &= (ev.min()>0) and rel<1e-4
print(f"  G1 {'PASS' if G1 else 'FAIL'} — all eigenvalues > 0 and the gap reproduces the lattice dispersion")
print(f"  ⇒ 'RP ⇒ H = -ln(T)/tau_0 self-adjoint ⇒ e^{{-iHt}} unitary' is REAL on TFT's lattice.")
print(f"  ⚠ DERIVED-NOT-SURPRISING: standard OS on a Gaussian chain. This is a CODE CHECK.")

# ─────────────────────────────────────────────────────────────── G2
hdr("G2 — WHICH FOUR-DERIVATIVE STRUCTURES DOES RP ADMIT?   D = -s + k^2 + M^2 + ks k^4 - km k^2 s + kt s^2")
print("  s = 4 sinh^2(E tau/2)/tau^2 >= 0 ;  z = e^{-E tau} ;  2 - z - 1/z = -tau^2 s")
def poles_residues(k, ks, km, kt):
    """D(z) = 0 with  s = -(2 - z - 1/z)/tau^2.  Multiply by z^2 to get a polynomial in z."""
    # s = (z + 1/z - 2)/tau^2
    # D = -s + (k^2+M^2+ks k^4) - km k^2 s + kt s^2
    #   = -(1+km k^2) s + C + kt s^2 ,  C = k^2+M^2+ks k^4
    C=k*k+M*M+ks*k**4
    a=1.0+km*k*k
    # in terms of y = z + 1/z - 2 :  D = -a y/tau^2 + C + kt y^2/tau^4
    # polynomial in z: multiply by z^2 tau^4
    if abs(kt)<1e-15:
        # -a y + C tau^2 = 0  =>  y = C tau^2 / a
        if abs(a)<1e-15: return [],[],C,a
        y=C*tau*tau/a
        ys=[y]
    else:
        disc=a*a - 4*kt*C
        if disc<0:
            ys=[(a+1j*math.sqrt(-disc))/(2*kt/tau**2)*1.0, (a-1j*math.sqrt(-disc))/(2*kt/tau**2)]
            ys=[(a+1j*math.sqrt(-disc))/(2*kt)*tau**2, (a-1j*math.sqrt(-disc))/(2*kt)*tau**2]
        else:
            ys=[(a+math.sqrt(disc))/(2*kt)*tau**2, (a-math.sqrt(disc))/(2*kt)*tau**2]
    zs=[]
    for y in ys:
        # z + 1/z = y + 2  =>  z^2 - (y+2) z + 1 = 0
        b=y+2
        r=np.roots([1.0,-b,1.0])
        for zz in r:
            if abs(zz)<1-1e-12: zs.append(zz)
    # residues of G = 1/D in the z-plane, via numerical derivative of D
    def Dz(z):
        y=z+1/z-2; s=y/tau**2
        return -(1.0+km*k*k)*s + C + kt*s*s
    res=[]
    for zz in zs:
        h=1e-7*(1+abs(zz))
        dD=(Dz(zz+h)-Dz(zz-h))/(2*h)
        res.append(1.0/dD)
    return zs,res,C,a

kmax=2.0/tau     # TFT's own spatial cutoff k_max = 2/ell_0
cases=[("3-point only               (ks=km=kt=0)",0.0,0.0,0.0),
       ("purely SPATIAL  E4  ks=+1  ",1.0,0.0,0.0),
       ("purely SPATIAL  E4  ks=+10 ",10.0,0.0,0.0),
       ("MIXED           E4  km=+1  ",0.0,1.0,0.0),
       ("MIXED           E4  km=-0.1",0.0,-0.1,0.0),
       ("MIXED           E4  km=-0.3",0.0,-0.3,0.0),
       ("PURE TIME       E4  kt=+0.1",0.0,0.0,0.1),
       ("PURE TIME       E4  kt=-0.1",0.0,0.0,-0.1)]
print(f"\n  {'structure':36s} {'#poles':>7s} {'all real':>9s} {'in disc':>8s} {'min residue':>13s}  RP?")
for nm,ks,km,kt in cases:
    ok_real=True; ok_disc=True; minres=1e99; npol=0
    for k in np.linspace(0.0,kmax,25):
        zs,res,C,a=poles_residues(k,ks,km,kt)
        npol=max(npol,len(zs))
        for zz,rr in zip(zs,res):
            if abs(np.imag(zz))>1e-9: ok_real=False
            if abs(zz)>=1: ok_disc=False
            minres=min(minres,float(np.real(rr)))
    rp = ok_real and ok_disc and minres>0
    print(f"  {nm:36s} {npol:7d} {str(ok_real):>9s} {str(ok_disc):>8s} {minres:13.5e}  {'✅ RP' if rp else '⛔ VIOLATED'}")

print(f"\n  ⇒ scanning km for the BOUND (k up to k_max = {kmax:.1f}/ell_0):")
lo=None
for km in np.arange(-1.0,1.01,0.02):
    good=True
    for k in np.linspace(0.0,kmax,40):
        zs,res,C,a=poles_residues(k,0.0,km,0.0)
        if len(zs)!=1 or abs(np.imag(zs[0]))>1e-9 or np.real(res[0])<=0: good=False; break
    if good and lo is None: lo=km
    if not good and lo is not None: break
print(f"    smallest admitted km on the grid = {lo:+.3f}   (analytic: a = 1 + km k^2 > 0 needs km > -1/k_max^2 = {-1/kmax**2:+.4f})")

# ─────────────────────────────────────────────────────────────── G3
hdr("G3 — Q14.15(b) PROPER: TIME-COUPLING BANDWIDTH OF THE *ACTUAL* M2(C) ACTION, POTENTIAL INCLUDED")
m2A,bA,sgA,lamB,mu4 = 1.0,1.0,0.25,0.20,0.30
def v2P(v): return (v[:4]+1j*v[4:]).reshape(2,2)
def Vpot(v):
    P=v2P(v); A=P@P.conj().T; A=(A+A.conj().T)/2
    Tr=np.real(np.trace(A)); Dt=max(np.real(np.linalg.det(A)),0.0)
    out=0.5*m2A*Tr-bA*(Tr*Tr-2*Dt)+sgA*(Tr**3-3*Tr*Dt)+lamB*Tr*Tr
    sq=math.sqrt(Dt)
    if sq>1e-9:
        c=math.sqrt(Tr+2*sq)
        out+=mu4*(2-np.real(np.trace(c*np.linalg.inv(A+sq*np.eye(2))@P)))
    return out
Nt=7
rng=np.random.default_rng(1415)
base=rng.normal(size=(Nt,8))*0.9+np.array([1.3,0,0,1.3,0,0,0,0])
def S_full(cfg, kinetic=True, potential=True):
    s=0.0
    if kinetic:
        for n in range(Nt-1):
            d=cfg[n+1]-cfg[n]; s+=float((d*d).sum())/tau
    if potential:
        for n in range(Nt): s+=tau*Vpot(cfg[n])
    return s
def band(kin,pot,e=1e-4):
    H=np.zeros((Nt,Nt))
    for m in range(Nt):
        for n in range(Nt):
            f=lambda sm,sn: S_full(
                base + np.eye(Nt)[:,None,m].reshape(Nt,1)*0 +
                (np.eye(Nt)[m][:,None]*sm*e*np.eye(8)[0]) +
                (np.eye(Nt)[n][:,None]*sn*e*np.eye(8)[0]), kin, pot)
            H[m,n]=(f(1,1)-f(1,-1)-f(-1,1)+f(-1,-1))/(4*e*e)
    return H
for nm,kin,pot in (("POTENTIAL ONLY (A5 + A3 + BREAK0)",False,True),
                   ("KINETIC ONLY (3-point stencil)   ",True,False),
                   ("FULL ACTION                      ",True,True)):
    H=band(kin,pot)
    bw=max(abs(m-n) for m in range(Nt) for n in range(Nt) if abs(H[m,n])>1e-6*max(np.abs(H).max(),1e-30))
    offdiag2=max(abs(H[m,n]) for m in range(Nt) for n in range(Nt) if abs(m-n)>=2) if Nt>2 else 0.0
    print(f"  {nm}  bandwidth = {bw}   max |coupling| at range>=2 : {offdiag2:.3e}")
print("  ⇒ the POTENTIAL is strictly DIAGONAL in time (bandwidth 0): every term in A5 + A3 + BREAK0")
print("    lives on ONE time slice, so it enters S_0 as a positive diagonal factor and CANNOT break RP.")
print("    ⇒ RP for the INTERACTING M2(C) action reduces to the TIME-DERIVATIVE structure alone = G2.")
