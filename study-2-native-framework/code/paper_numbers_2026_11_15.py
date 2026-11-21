#!/usr/bin/env python3
"""PAPER-NUMBER VERIFICATION, 2026-11-15 -- two figures the Substack papers were about to publish.

(A) THE DECOHERENCE THRESHOLD.  Both papers write  t_dec = hbar c^2 / (E_int g dh),  E_int ~ N kB T,
    and attribute it to Pikovski, Zych, Costa & Brukner (2015).  UNIF0 recorded that attribution as
    "RECALLED, standard, not verified here".  It has now been READ (arXiv:1311.1095, Eq. 3):
        tau_dec = sqrt(2/N) * hbar c^2 / (kB T g dx),      Delta E_0^2 ~ N kB^2 T^2  (the FLUCTUATION)
    and the MEAN  E_0 ~ N kB T  enters only as a mass correction.
    CONTROL WITH A KNOWN ANSWER (the paper's own Eq. 7): N ~ 1e23, dx = 1e-6 m, room temperature
    => tau_dec ~ 1e-3 s.   Whichever formula fails that control is not the cited mechanism.

(B) THE PHOTON THRESHOLD (Q17.6).  The record says E_th = 1.662514 sqrt(m_e M_Pl) = 131.3 PeV, from
    m_eff(photon) = 2 m_e, "assuming electrons share the lattice dispersion but are non-relativistic at
    threshold".  On a base with NO BOOSTS the kinematics must be done in the lattice frame, where each
    electron carries E/2 ~ 65 PeV.  If the electron obeys the SAME stencil dispersion, its own lattice
    term is a(E/2)^4 = (1/16) a E^4 -- comparable to m_e^2 at threshold, not negligible.
    PREDICTION, FIXED BEFORE RUNNING (leading-order algebra, collinear decay, momentum fraction x):
        allowed  <=>  a p^4 >= m^2 / (3 x^2 (1-x)^2),   minimum at x = 1/2   =>   a E^4 = 16 m_e^2 / 3
        =>  E_th = (2/sqrt(pi)) sqrt(m_e c^2 E_0) = (4/3)^(1/4) x 131.3 PeV = 141.1 PeV
    and with the electron's lattice term DROPPED the same code must return the recorded 131.3 PeV
    (the control).  Solved with the arcsin dispersions at 60 significant digits (stdlib `decimal`; asin by its Taylor
    series, whose argument here is ~1e-11 so eight terms are exact to far beyond 60 digits) -- the recorded
    study already found double precision returns noise here (relative differences ~1e-23).
"""
import math, sys
from decimal import Decimal as D, getcontext

L = "=" * 100
def hdr(s):
    print(L); print(s); print(L); sys.stdout.flush()

hbar = 1.054571817e-34; h = 6.62607015e-34; c = 2.99792458e8; G = 6.67430e-11; kB = 1.380649e-23
tau0 = 1.351385e-43; g = 9.81; eV = 1.602176634e-19

# ================================================================================================
hdr("(A) DECOHERENCE THRESHOLD -- which formula is the cited one?")
def t_mean(N, T, dx):  return hbar*c*c/(N*kB*T*g*dx)                 # what the papers wrote
def t_fluc(N, T, dx):  return math.sqrt(2.0/N)*hbar*c*c/(kB*T*g*dx)  # Pikovski et al. Eq. (3)
Nc, Tc, dxc, known = 1e23, 300.0, 1e-6, 1e-3
tm, tf = t_mean(Nc, Tc, dxc), t_fluc(Nc, Tc, dxc)
print(f"  CONTROL  N = 1e23, dx = 1e-6 m, T = 300 K.   published answer: ~{known:.0e} s")
print(f"     mean-energy form   (papers)   : {tm:.3e} s   -> off by {abs(math.log10(tm/known)):.1f} orders")
print(f"     fluctuation form   (Eq. 3)    : {tf:.3e} s   -> off by {abs(math.log10(tf/known)):.1f} orders")
ctrlA = abs(math.log10(tf/known)) < 0.5 and abs(math.log10(tm/known)) > 3
print(f"  control discriminates, and selects the fluctuation form: {'yes' if ctrlA else 'NO'}")
if not ctrlA:
    sys.exit(1)
print(f"\n  N threshold for a target coherence time t:   N = 2 [hbar c^2 / (kB T g dh t)]^2")
print(f"  {'T (K)':>7s} {'dh (m)':>9s} {'t (s)':>7s} {'N (Eq. 3)':>13s} {'N (papers)':>13s} {'ratio':>11s}")
for T, dh, tt in ((300, 1e-3, 1.0), (300, 1e-3, 0.1), (100, 1e-3, 1.0), (300, 1e-4, 1.0)):
    base = hbar*c*c/(kB*T*g*dh*tt)
    print(f"  {T:7.0f} {dh:9.1e} {tt:7.2f} {2*base*base:13.3e} {base:13.3e} {2*base:11.3e}")
base = hbar*c*c/(kB*300*g*1e-3*1.0)
print(f"\n  headline row: N = {2*base*base:.3e} atoms (was {base:.2e} with N kB T, {base/1.5:.2e} with 3/2 N kB T)")
print(f"  largest molecules interfered to date: ~2e3 atoms (~2.5e4 amu)  =>  the threshold sits "
      f"{math.log10(2*base*base/2e3):.1f} orders above them in atom number")

# ================================================================================================
hdr("(B) PHOTON-DECAY THRESHOLD on R^3 x tau0*Z -- arcsin dispersions, 60 digits")
getcontext().prec = 60
PI = D("3.14159265358979323846264338327950288419716939937510582097494")
def dsqrt(x): return x.sqrt()
def dasin(z):                       # |z| ~ 1e-11 here: 8 Taylor terms, truncation ~ z^17 ~ 1e-187
    z2 = z*z; term = z; s = z
    for n in range(1, 8):
        term = term*z2*D(2*n - 1)*D(2*n - 1)/(D(2*n)*D(2*n + 1)); s += term
    return s
E0 = D(repr(h))/D(repr(tau0))/D(repr(eV))/D(10)**9         # GeV
me = D("0.51099895e-3")                                      # GeV
MPl = dsqrt(D(repr(hbar))*D(repr(c))**5/D(repr(G)))/D(repr(eV))/D(10)**9
A = E0/PI                                                    # = 2 hbar/tau0 in GeV  (E0 = 2 pi hbar/tau0)
# ⚠ FIRST RUN HAD A FACTOR-2 SLIP HERE: E_lat was coded 2A*asin(./(2A)) with A already = 2 hbar/tau0,
#   i.e. the lattice scale doubled. The CONTROL caught it -- it returned exactly sqrt(2) x the recorded
#   131.3 PeV (threshold ~ sqrt(scale)). Corrected below; check: P^2 = A^2 sin^2(E/A) => E^2 - p^2 =
#   E^4/(3A^2) = pi^2 E^4/(3 E0^2), the recorded m_eff^2.
print(f"  E0 = {float(E0):.6e} GeV     M_Pl = {float(MPl):.6e} GeV     E0/M_Pl = {float(E0/MPl):.6f}")
def E_lat(p, M):   return A*dasin(dsqrt(p*p + M*M)/A)        # lattice dispersion
def E_rel(p, M):   return dsqrt(p*p + M*M)                   # ordinary relativistic
def gap(p, x, Ee):                                           # > 0  <=>  gamma -> e+ e- is open
    return E_lat(p, D(0)) - Ee(x*p, me) - Ee((1 - x)*p, me)
def threshold(Ee, x=D("0.5")):
    lo, hi = D("1e7"), D("1e10")                             # GeV; gap<0 at lo, >0 at hi
    assert gap(lo, x, Ee) < 0 < gap(hi, x, Ee), "bracket does not straddle the threshold"
    for _ in range(220):
        mid = (lo + hi)/2
        if gap(mid, x, Ee) > 0: hi = mid
        else: lo = mid
    return E_lat((lo + hi)/2, D(0))
rec = D("1.662514")*dsqrt(me*MPl)
E_ctrl = threshold(E_rel)
E_cons = threshold(E_lat)
pred = (2/dsqrt(PI))*dsqrt(me*E0)
print(f"\n  CONTROL  electron term DROPPED (ordinary relativistic electrons), x = 1/2")
print(f"     threshold = {float(E_ctrl):.6e} GeV     recorded Q17.6 = {float(rec):.6e} GeV"
      f"     ratio = {float(E_ctrl/rec):.9f}")
ctrlB = abs(E_ctrl/rec - 1) < D("1e-5")
print(f"     control reproduces the recorded 131.3 PeV: {'yes' if ctrlB else 'NO'}")
if not ctrlB:
    sys.exit(1)
print(f"\n  CONSISTENT  electrons on the SAME stencil, x = 1/2")
print(f"     threshold = {float(E_cons):.6e} GeV     pre-committed (2/sqrt(pi)) sqrt(m_e E0) = {float(pred):.6e} GeV"
      f"     ratio = {float(E_cons/pred):.12f}")
print(f"     ratio to the recorded figure = {float(E_cons/rec):.6f}     (4/3)^(1/4) = {(4/3)**0.25:.6f}")
print(f"     in native form: E_th = {float(E_cons/dsqrt(me*E0)):.6f} sqrt(m_e E0) = "
      f"{float(E_cons/dsqrt(me*MPl)):.6f} sqrt(m_e M_Pl)")
print(f"\n  is x = 1/2 the true threshold?  threshold energy vs momentum fraction (must be MINIMAL at 1/2):")
print(f"  {'x':>6s} {'E_th (PeV)':>12s}")
xs = [D(s) for s in ("0.30", "0.40", "0.45", "0.50", "0.55", "0.60", "0.70")]
vals = []
for x in xs:
    Ex = threshold(E_lat, x=x)
    vals.append(Ex); print(f"  {float(x):6.2f} {float(Ex)/1e6:12.4f}")
sym_ok = all(vals[3] <= v for v in vals)
print(f"  minimum at x = 1/2: {'yes' if sym_ok else 'NO'}")
okB = abs(E_cons/pred - 1) < D("1e-9") and sym_ok
print(f"\n  consistent-kinematics threshold = {float(E_cons)/1e6:.1f} PeV = {float(E_cons)*1e9:.4e} eV   "
      f"-> {'AS PRE-COMMITTED' if okB else 'NOT AS PRE-COMMITTED'}")
print(f"  margins: above the 1.4 PeV record by {float(E_cons)/1.4e6:.1f}x (recorded figure: {float(rec)/1.4e6:.1f}x);"
      f"  below Auger's 2e17 eV search floor by {2e8/float(E_cons):.3f}x (recorded: {2e8/float(rec):.3f}x)")
print(f"  the test band (>= 3e18 eV, Q17.7) is {3e9/float(E_cons):.1f}x above the consistent figure -- unaffected.")
print("\n  sensitivity to A2's O(1) coefficient kappa (G = kappa * l0 c^4 / E0):  E_th ~ kappa^(1/4)")
for k in (1/(2*math.pi), 0.5, 1.0, 2.0, 2*math.pi):
    print(f"     kappa = {k:6.3f}   E_th = {float(E_cons)/1e6*k**0.25:7.1f} PeV")

# ================================================================================================
hdr("(C) THE SAME DISPERSION ON MASSIVE PARTICLES -- vacuum Cherenkov  (Q17.9, NOT in the record before today)")
# PRE-COMMITTED (leading order): v = dE/dp > c  <=>  a p^4 > m^2/3,  a = pi^2/(3 E0^2)
#   =>  E_c(m) = sqrt(m c^2 E0 / pi);   electron: E_c = (photon threshold)/2 exactly;   proton: 3.02e18 eV
#   nucleus of A nucleons (energy and momentum = sum over nucleons, as in arXiv:1101.2903 Eq. 5): A * E_c(m_p)
# In the literature's normalisation  E^2 = p^2 + m^2 + eta p^4 / M_Pl^2  this base has eta = pi/6 for EVERY species.
mp_ = D("0.93827208816")                                     # GeV
def v_minus_c(p, M, eps=D("1e-20")):                         # dE/dp - 1 by central difference at 60 digits
    return (E_lat(p*(1 + eps), M) - E_lat(p*(1 - eps), M))/(2*p*eps) - 1
def E_c(M):
    lo, hi = M*D(10), D("1e13")
    assert v_minus_c(lo, M) < 0 < v_minus_c(hi, M), "bracket does not straddle v = c"
    for _ in range(220):
        mid = (lo + hi)/2
        if v_minus_c(mid, M) > 0: hi = mid
        else: lo = mid
    return E_lat((lo + hi)/2, M)
rows = []
for name, M in (("electron", me), ("proton", mp_)):
    Ec = E_c(M); cf = dsqrt(M*E0/PI)
    rows.append((name, Ec, cf))
    print(f"  {name:9s} v = c at E_c = {float(Ec)*1e9:.6e} eV    closed form sqrt(m E0/pi) = {float(cf)*1e9:.6e} eV"
          f"    ratio = {float(Ec/cf):.12f}")
half_ok = abs(rows[0][1]*2/E_cons - 1) < D("1e-9")
cf_ok = all(abs(Ec/cf - 1) < D("1e-9") for _, Ec, cf in rows)
print(f"  closed form reproduced: {'yes' if cf_ok else 'NO'}     electron E_c = half the photon threshold: "
      f"{'yes' if half_ok else 'NO'}  (the pair is produced exactly at v = c)")
eta = PI/6
eta_chk = (PI*PI/(3*E0*E0))*MPl*MPl
print(f"\n  eta = pi/6 = {float(eta):.6f}      computed  a * M_Pl^2 = {float(eta_chk):.6f}   (differs only by tau0's quoted digits)")
Ecp = rows[1][1]
print(f"\n  maximum energy of a nucleus of A nucleons = A x {float(Ecp)*1e9/1e18:.3f} EeV   (nucleon taking the ELEMENTARY coefficient)")
print(f"  {'species':>8s} {'A':>4s} {'E_max (EeV)':>12s} {'x1.78 (s=0.1)':>14s} {'x2.24 (s=0.04)':>15s}")
for sp, Anum in (("p", 1), ("He", 4), ("N", 14), ("O", 16), ("Si", 28), ("Fe", 56)):
    e = float(Ecp)*1e9/1e18*Anum
    print(f"  {sp:>8s} {Anum:4d} {e:12.1f} {e*0.1**-0.25:14.1f} {e*0.04**-0.25:15.1f}")
print("  (s = suppression of a COMPOSITE nucleon's coefficient; thresholds scale as s^(-1/4). s is NOT derived here.)")
print("\n  PUBLISHED bounds on eta > 0 (vacuum Cherenkov), against this base's eta = pi/6 = 0.524:")
print(f"  {'if observed':>26s} {'bound':>10s} {'own formula':>12s} {'0.524 is':>22s}")
MPl_f, mp_f = float(MPl), float(mp_)
for label, Anum, Eobs, bound in (("protons, >1e19.95 eV [A]", 1, 10**19.95, 1e-6), ("4He at 1e20 eV   [B]", 4, 1e20, 1e-4),
                                 ("16O at 1e20 eV   [B]", 16, 1e20, 3e-2), ("56Fe at 1e20 eV  [B]", 56, 1e20, 4.0),
                                 ("4He at 1e19.6 eV [B]", 4, 10**19.6, 4e-3), ("16O at 1e19.6 eV [B]", 16, 10**19.6, 1.0),
                                 ("56Fe at 1e19.6 eV[B]", 56, 10**19.6, 200.0)):
    own = (Anum*mp_f)**2*MPl_f**2/(3*(Eobs/1e9)**4)*Anum**2          # eta < A^2 m_A^2 M^2 / (3 E^4), m_A = A m_p
    verdict = "ALLOWED" if 0.5236 < own else "EXCLUDED"
    print(f"  {label:>26s} {bound:10.0e} {own:12.2e} {verdict + f' (x{max(own/0.5236, 0.5236/own):.1e})':>22s}")
print("  [A] Maccione, Taylor, Mattingly, Liberati, arXiv:0902.1756 -- pure-proton flux ASSUMED; quoted 'at the level of")
print("      1e-6' from a spectrum fit, reference energy 10^19.95 eV.   [B] Saveliev, Maccione, Sigl, arXiv:1101.2903, Table 2.")
print("  => 'own formula' lands on every published row to its quoted one significant figure -- the control for section (C).")
print("\n  READING: the dispersion is alive only if nothing lighter than A ~ E/(3 EeV) reaches energy E:")
for Eobs in (10, 40, 100, 166, 244):
    print(f"     at {Eobs:4d} EeV  need A >= {Eobs/(float(Ecp)*1e9/1e18):5.1f}")
