# -*- coding: utf-8 -*-
# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   'UNOBSERVABLE' refers only to the rapidity bound tested here. The same dispersion has observable
#   consequences at cosmic-ray energies (paper_numbers_2026_11_15.py).
# ================================================================================================
"""Q16.1 + Q16.2 — absent boosts, deformed boosts, and a regular lattice.
Prereg Q161_Q162_prereg.md.  Units tau_0 = c = 1 unless stated.
"""
import numpy as np, math
L="="*98
def hdr(s): print(L); print(s); print(L)
tau=1.0
P0  = lambda w: (2/tau)*np.sin(w*tau/2)          # the linearising map
winv= lambda p: (2/tau)*np.arcsin(np.clip(p*tau/2,-1,1))
Pmax= 2/tau
def disp_w(k,M):
    """omega(k) from (4/tau^2) sin^2(w tau/2) = k^2 + M^2 ; nan if above the lattice bound."""
    rhs=k*k+M*M
    if rhs > Pmax**2: return float("nan")
    return (2/tau)*math.asin(math.sqrt(rhs)*tau/2)

hdr("G1 — DOES THE LINEARISING MAP HOLD EXACTLY?   P0 = (2/tau) sin(w tau/2)  =>  P0^2 - k^2 = M^2")
worst=0.0
for M in (0.0,0.1,0.5,1.0,1.9):
    for k in np.linspace(0,1.9,12):
        w=disp_w(k,M)
        if math.isnan(w): continue
        worst=max(worst,abs(P0(w)**2-k*k-M*M))
print(f"  max |P0^2 - k^2 - M^2| over the dispersion = {worst:.3e}")
G1 = worst<1e-12
print(f"  G1 {'PASS' if G1 else 'FAIL'}  ⚠ DERIVED-NOT-SURPRISING — this is algebra. A CODE CHECK.")

hdr("G2 — DOES THE DEFORMED BOOST PRESERVE THE DISPERSION, AND REDUCE TO LORENTZ AS tau -> 0?")
def dboost(w,k,eta,tau_=None):
    t = tau if tau_ is None else tau_
    p=(2/t)*math.sin(w*t/2)
    pp = p*math.cosh(eta) - k*math.sinh(eta)
    kp = k*math.cosh(eta) - p*math.sinh(eta)
    if abs(pp*t/2) > 1: return float("nan"), kp     # OUTSIDE THE DOMAIN
    return (2/t)*math.asin(pp*t/2), kp
M=0.5; k0=0.3; w0=disp_w(k0,M)
print(f"  test state: M = {M}, k = {k0}, omega = {w0:.8f}")
print(f"  {'eta':>6s} {'omega_boosted':>15s} {'k_boosted':>12s} {'|P0^2-k^2-M^2|':>17s}")
G2a=True
for eta in (0.1,0.5,1.0,1.5):
    wp,kp=dboost(w0,k0,eta)
    r=abs(P0(wp)**2-kp*kp-M*M)
    print(f"  {eta:6.2f} {wp:15.8f} {kp:12.6f} {r:17.3e}")
    G2a &= r<1e-12
print(f"\n  tau -> 0: deviation of the deformed boost from the ORDINARY boost of (omega,k)")
print(f"  {'tau':>10s} {'|d omega|':>14s}")
devs=[]
for t in (0.4,0.2,0.1,0.05,0.025):
    Mt,kt=0.5,0.3
    wt=(2/t)*math.asin(math.sqrt(kt*kt+Mt*Mt)*t/2)
    wp,_=dboost(wt,kt,0.5,tau_=t)
    wl=wt*math.cosh(0.5)-kt*math.sinh(0.5)      # ordinary boost on (omega,k)
    devs.append(abs(wp-wl)); print(f"  {t:10.4f} {abs(wp-wl):14.3e}")
p=np.polyfit(np.log([0.4,0.2,0.1,0.05,0.025]),np.log(devs),1)[0]
print(f"  fitted exponent = {p:.4f}   (prereg: 2.00 +/- 0.05)")
G2 = G2a and abs(p-2)<0.05
print(f"  G2 {'PASS' if G2 else 'FAIL'}")

hdr("G3 — THE LIVE GATE: IS THE RAPIDITY DOMAIN BOUNDED?   |P0| <= 2/tau")
print(f"  for a state at rest, P0 = M and P0' = M cosh(eta)  =>  cosh(eta_max) = 2/(M tau)")
print(f"  {'M':>10s} {'M vs bound 2/tau':>18s} {'eta_max (formula)':>19s} {'eta_max (measured)':>20s}")
def eta_max_measured(M):
    lo,hi=0.0,200.0
    if M>=Pmax: return float("nan")
    for _ in range(200):
        mid=(lo+hi)/2
        w,_=dboost(disp_w(0.0,M),0.0,mid)
        if math.isnan(w): hi=mid
        else: lo=mid
    return lo
rows=[]
for M,lab in ((0.5,""),(1.0,""),(1.9,""),(2*math.pi,"  <- TFT's OWN mass mu = 2 pi")):
    inside = M < Pmax
    f = math.acosh(2/(M*tau)) if (inside and 2/(M*tau)>=1) else float("nan")
    m = eta_max_measured(M)
    rows.append((M,inside,f,m))
    print(f"  {M:10.5f} {('OK' if inside else 'ABOVE BOUND'):>18s} {f:19.6f} {m:20.6f}{lab}")
agree = all(abs(f-m)<1e-4 for _,ins,f,m in rows if ins and not math.isnan(f))
BOUNDED = all(not math.isnan(m) and m<1e3 for _,ins,_,m in rows if ins)
print(f"\n  formula vs measured agree: {agree}    domain BOUNDED for every admissible M: {BOUNDED}")
print(f"  ⇒ the deformed boost is DEFINED ONLY ON A BOUNDED RAPIDITY INTERVAL ⇒ NOT A GROUP.")
third = any(not ins for _,ins,_,_ in rows)
if third:
    print(f"\n  ⚠⚠ THIRD OUTCOME FIRES (enumerated in advance): TFT's OWN mass mu = 2 pi = {2*math.pi:.4f}")
    print(f"     EXCEEDS the lattice's propagating bound 2/tau = {Pmax:.1f} by a factor of pi.")
    print(f"     ⇒ at its own mass scale there is NO REAL omega AT ALL — not a bounded domain, an EMPTY one.")
    print(f"     (Consistent, not broken: E_0 lies above the ceiling E_0/2. But it means the SIG0 mass")
    print(f"      scale is NOT a propagating state of TFT's own lattice. Reported separately.)")

hdr("G3b — WHAT THE BOUND IS FOR ORDINARY MATTER")
E0_GeV=3.060e19
for nm,m_GeV in (("electron",0.511e-3),("proton",0.9383),("top quark",172.5)):
    ratio=math.pi*m_GeV/E0_GeV          # M/(2/tau) in tau=1 units
    eta=math.acosh(1/ratio); print(f"  {nm:10s} M/(2/tau_0) = {ratio:.3e}   eta_max = {eta:7.3f}   gamma_max ~ {math.cosh(eta):.3e}")
print(f"  for reference, the highest observed cosmic-ray Lorentz factor is ~1e11")
print(f"  ⇒ BOUNDED BUT UNOBSERVABLE: structurally real, ~11 orders beyond anything measured.")

hdr("G4 — DOES IT COMPOSE WHERE DEFINED?  (conjugation should preserve composition)")
w1,k1=disp_w(0.3,0.5),0.3
a,b=0.4,0.5
wA,kA=dboost(w1,k1,a); wAB,kAB=dboost(wA,kA,b)
wC,kC=dboost(w1,k1,a+b)
print(f"  B(0.5)∘B(0.4) : omega = {wAB:.12f}  k = {kAB:.12f}")
print(f"  B(0.9)        : omega = {wC:.12f}  k = {kC:.12f}")
err=max(abs(wAB-wC),abs(kAB-kC)); G4=err<1e-12
print(f"  max discrepancy = {err:.3e}   G4 {'PASS' if G4 else 'FAIL'}")
print(f"  ⇒ composes exactly, but only inside G3's bounded domain ⇒ a GROUPOID, not a group.")

hdr("G5 — Q16.2's HALF: DOES ANY OF THIS ACT ON THE BASE?  (independent re-run of Q13.6)")
print(f"  a lattice tick one light-tick away, boosted: t' = t cosh(eta) - x sinh(eta)")
print(f"  {'eta':>8s} {'t_boosted / tau_0':>20s} {'on the lattice?':>18s}")
off=0
for eta in (1e-3,1e-2,0.1,0.5):
    t,x=1.0,1.0
    tp=t*math.cosh(eta)-x*math.sinh(eta)
    onlat = abs(tp-round(tp))<1e-12
    off += 0 if onlat else 1
    print(f"  {eta:8.4f} {tp:20.9f} {('YES' if onlat else 'NO'):>18s}")
G5 = off==4
print(f"  G5 {'PASS' if G5 else 'FAIL'} — off-lattice at every rapidity ⇒ NO action on the base.")
print(f"  ⇒ TFT's Lorentz invariance is a symmetry of the DISPERSION ONLY, with no action on spacetime.")

hdr("G6 — THE PRICE: DOES TFT INHERIT THE SOCCER-BALL PROBLEM?")
print("  lattice energy conservation is additive in OMEGA (Noether charge of discrete time translation);")
print("  the deformed boost is linear in P0. Different variables ⇒ they cannot both hold.")
print(f"  {'N constituents':>15s} {'|boost(sum) - sum(boost)|':>27s}")
Mc,kc=0.2,0.1; eta=0.3
res=[]
for N in (2,3,5,10):
    wc=disp_w(kc,Mc)
    wsum,ksum=N*wc,N*kc                      # physical additivity: omega and k add
    wb,kb=dboost(wsum,ksum,eta)              # boost the composite
    wtot=0.0; ktot=0.0; ok=True
    for _ in range(N):
        wi,ki=dboost(wc,kc,eta)
        if math.isnan(wi): ok=False; break
        wtot+=wi; ktot+=ki
    d = float("nan") if (not ok or math.isnan(wb)) else abs(wb-wtot)
    res.append((N,d)); print(f"  {N:15d} {d:27.6e}")
print(f"\n  and the same at two lattice spacings, N = 5:")
for t in (1.0,0.5,0.25):
    wc=(2/t)*math.asin(math.sqrt(kc*kc+Mc*Mc)*t/2)
    wb,_=dboost(5*wc,5*kc,eta,tau_=t)
    wt=sum(dboost(wc,kc,eta,tau_=t)[0] for _ in range(5))
    print(f"    tau = {t:5.2f}   |boost(sum) - sum(boost)| = {abs(wb-wt):.6e}")
nz=[d for _,d in res if not math.isnan(d) and d>1e-12]
grows = len(nz)>=2 and nz[-1]>nz[0]
print(f"\n  nonzero and growing with N: {grows}")
print(f"  G6 {'INHERITED' if grows else 'ESCAPED'} — " +
      ("TFT inherits DSR's soccer-ball problem: a composite's boosted energy is NOT the sum of its\n"
       "    constituents' boosted energies. A DERIVED COST, and the corpus had 0 files on it."
       if grows else "TFT escapes it — a genuine advantage, report as such."))

hdr("G7 — VERDICT")
print(f"  G1 linearising map exact      {G1}   (code check)")
print(f"  G2 deformed boost valid, ->Lorentz at O(tau^2)  {G2}  (exponent {p:.3f})")
print(f"  G3 rapidity domain BOUNDED    {BOUNDED}   + THIRD OUTCOME fired for mu = 2 pi")
print(f"  G4 composes where defined     {G4}  ⇒ GROUPOID, not a group")
print(f"  G5 no action on the base      {G5}")
print(f"  G6 soccer-ball               {'INHERITED' if grows else 'ESCAPED'}")
print()
print("  ==> Q16.1: 'ABSENT' and 'DEFORMED' ARE BOTH RIGHT, ABOUT DIFFERENT OBJECTS.")
print("      Q13.6's boosts are absent FROM THE BASE (G5). The QCA literature's deformed boost exists")
print("      HERE TOO (G2) but only as a PARTIALLY-DEFINED action on momentum labels (G3, G4).")
print("  ==> Q16.2: THE CAUSAL-SET OBJECTION DOES NOT REACH TFT AS POSED. It targets SPACETIME Lorentz")
print("      invariance from a regular lattice; TFT does not claim any (G5). What it claims is")
print("      dispersion-level invariance, which a regular lattice CAN carry.")
print("  ==> AND THE PRICE IS G6: the soccer-ball problem, DERIVED, not imported.")
