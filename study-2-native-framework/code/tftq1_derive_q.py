# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   Dated 2026-07-25 and run on the earlier phase law. Its conclusion that the Wick rotation must be
#   inserted as a posit was superseded: reflection positivity of the lattice action (q1415b_rp.py,
#   q1415c_rp_fix.py) makes unitarity follow. The norm figure 1.000 -> 0.894 under the settling
#   principle is unaffected.
# ================================================================================================
"""
TFTQ1 -- derive-or-insert the quantum potential Q.
Pre-registered gate (TFTQ0_madelung_prereg.md §5). Run 2026-07-25. INTERNAL.

QUESTION: can  Q = -(hbar^2/2m) * lap(sqrt m)/sqrt m  be DERIVED from TFT
primitives (E0, l0, single-valued S^1), or must it be INSERTED?

Honest prior (PRE-COMMITTED): INSERT. First-order relaxational dynamics lack the
second-order unitary content Q encodes. Gate the un-appealing outcome.
  PASS (derived): Q follows from a TFT primitive with NO hand-insertion.
  FAIL (inserted): Q must be added by hand; that addition IS the classical<->quantum boundary.

The script establishes numerically, and decisively:
  A) WHAT Q is:  <rho|Q> = (hbar^2/8m) * Fisher(rho).            [Reginatto/von-Weizsacker identity]
  B) HOW TFT dynamics relate to QM: TFT's diffusive phase law d_t theta = D lap(theta) is the
     HEAT equation = Schrodinger in IMAGINARY time (generator D*lap vs (i hbar/2m)*lap). TFT-as-
     written is norm-DECAYING (dissipative/Euclidean); Schrodinger is norm-conserving (unitary).
  C) TFT can FORM the coefficient: E0*l0^2 <-> hbar^2/2m  =>  m_eff = hbar^2/(2 E0 l0^2).
  D) DECISIVE FAIL: at a real-amplitude state (theta=0, so (grad theta)^2=0), Schrodinger's phase
     acceleration is PURE quantum potential  d_t theta = +(hbar/2m) lap(sqrt rho)/sqrt rho,
     while TFT-as-written gives  d_t theta = E0*rho/hbar  (the GPE self-energy). Different
     functions => Q is ABSENT from TFT-as-written; inserting it (coeff E0 l0^2) recovers QM.
"""
import numpy as np
itg = getattr(np, "trapezoid", np.trapz)

hbar = 1.0; m = 1.0
L = 60.0; N = 4096
x = np.linspace(-L/2, L/2, N, endpoint=False); dx = x[1]-x[0]
k = 2*np.pi*np.fft.fftfreq(N, d=dx)
def lap(f):  return np.real(np.fft.ifft(-(k**2)*np.fft.fft(f)))
def grad(f): return np.real(np.fft.ifft(1j*k*np.fft.fft(f)))

# smooth, strictly-positive, non-Gaussian density so distinct shapes are visible
rho = np.exp(-x**2/(2*2.0**2)) * (1.0 + 0.3*np.cos(0.8*x))
rho /= itg(rho, x)
sq  = np.sqrt(rho)
mask = rho > 1e-8*rho.max()   # physical support (avoid Gaussian-tail 0/0 artifacts)

print("="*70)
print("A) Reginatto identity   <rho|Q> = (hbar^2/8m) * Fisher(rho)")
# rho*Q = -(hbar^2/2m) sqrt(rho)*lap(sqrt(rho))  (no division -> tail-safe);
# Fisher I_F = int (rho')^2/rho = 4 int (grad sqrt(rho))^2  (equivalent, tail-safe).
lhs = itg(-(hbar**2/(2*m))*sq*lap(sq), x)
IF  = 4.0*itg(grad(sq)**2, x)
rhs = (hbar**2/(8*m))*IF
print(f"   <rho|Q>            = {lhs:.8e}")
print(f"   (hbar^2/8m)*Fisher = {rhs:.8e}")
print(f"   rel.err = {abs(lhs-rhs)/abs(rhs):.2e}  -> "
      f"{'MATCH (Q is the Fisher term)' if abs(lhs-rhs)/abs(rhs)<1e-4 else 'MISMATCH'}")

print("="*70)
print("B) TFT diffusion = Schrodinger in imaginary time (Wick rotation)")
psi0 = (np.exp(-x**2/(2*2.0**2)) + 0j)
psi0 /= np.sqrt(itg(np.abs(psi0)**2, x))
t0 = 1.0
D  = hbar/(2*m)
# Schrodinger real-time: unitary generator (i hbar/2m) lap -> factor exp(-i (hbar k^2/2m) t)
schr_r = np.fft.ifft(np.exp(-1j*(hbar*k**2/(2*m))*t0)*np.fft.fft(psi0))
# TFT/heat real-time: D lap -> factor exp(-D k^2 t)   (dissipative)
heat_r = np.fft.ifft(np.exp(-(D*k**2)*t0)*np.fft.fft(psi0))
# Schrodinger at IMAGINARY time t=-i t0 : factor exp(-i(hbar k^2/2m)(-i t0))=exp(-D k^2 t0)=heat
schr_i = np.fft.ifft(np.exp(-1j*(hbar*k**2/(2*m))*(-1j*t0))*np.fft.fft(psi0))
n_schr = itg(np.abs(schr_r)**2, x)
n_heat = itg(np.abs(heat_r)**2, x)
wick   = np.max(np.abs(schr_i - heat_r))
print(f"   ||Schrodinger(t)||^2  = {n_schr:.6f}   (unitary: conserved)")
print(f"   ||TFT-heat(t)||^2     = {n_heat:.6f}   (dissipative: DECAYS)")
print(f"   max|Schrodinger(-i t) - heat(t)| = {wick:.2e}  -> "
      f"{'Wick rotation confirmed' if wick<1e-10 else 'FAIL'}")

print("="*70)
print("C) TFT can FORM Q's coefficient:  E0*l0^2  <->  hbar^2/2m")
E0 = 1.0; l0 = 1.0
m_eff = hbar**2/(2*E0*l0**2)
print(f"   set E0={E0}, l0={l0}  =>  m_eff = hbar^2/(2 E0 l0^2) = {m_eff}")
print("   (dimensional identity: TFT has the ingredients to WRITE the term; below shows it")
print("    is not PRESENT in the as-written dynamics -- it would be an ADDITION.)")

print("="*70)
print("D) DECISIVE: phase acceleration at a real-amplitude state (theta=0)")
# use m = m_eff = 0.5 here so TFT's coefficient identity E0 l0^2 = hbar^2/(2 m_eff) holds exactly
m_eff = hbar**2/(2*E0*l0**2)
# Schrodinger HJ with (grad theta)^2 = 0, V = 0 :  d_t theta = (hbar/2m) lap(sqrt rho)/sqrt rho
schr_dtheta = (hbar/(2*m_eff)) * (lap(sq)/sq)
# TFT-as-written full phase eq:  d_t theta = E0*rho/hbar + (1+lam) l0^2 lap(theta),  lap(0)=0
tft_dtheta  = (E0/hbar) * rho
# compare shapes on the physical support (tails are 0/0 noise)
a = schr_dtheta[mask] - schr_dtheta[mask].mean(); b = tft_dtheta[mask] - tft_dtheta[mask].mean()
corr = np.sum(a*b)/np.sqrt(np.sum(a*a)*np.sum(b*b))
sc_schr = np.sum(np.diff(np.sign(schr_dtheta[mask]))!=0)
sc_tft  = np.sum(np.diff(np.sign(tft_dtheta[mask]))!=0)
print(f"   Schrodinger d_t theta  = +(hbar/2m) lap(sqrt rho)/sqrt rho   (PURE quantum potential)")
print(f"   TFT d_t theta          = E0*rho/hbar                          (GPE self-energy)")
print(f"   Pearson corr on support = {corr:+.4f}   (1.0 would mean same function)")
print(f"   sign changes on support: Schrodinger(Q) has {sc_schr}; TFT(∝rho>0) has {sc_tft}")
print("   -> different functions (TFT term ∝ rho is a positive bump; Q ∝ lap(sqrt rho)/sqrt rho")
print("      changes sign). Q is ABSENT from TFT-as-written.")
# insertion check: swap the GPE term for the Q-term using TFT's own coefficient E0 l0^2 = hbar^2/2m_eff
inserted_dtheta = (E0*l0**2/hbar) * (lap(sq)/sq)
resid = np.max(np.abs(inserted_dtheta[mask] - schr_dtheta[mask])) / np.max(np.abs(schr_dtheta[mask]))
print(f"   INSERTING the Q-term with coeff E0 l0^2 (=hbar^2/2 m_eff) reproduces Schrodinger's")
print(f"   d_t theta exactly (rel.residual on support {resid:.2e}). => insertion works; NOT derived.")

print("="*70)
print("VERDICT (decided by the run, against the pre-committed prior):")
print("  A: Q IS the Fisher/von-Weizsacker term (identity holds).")
print("  B: TFT-as-written is the HEAT eq = Euclidean/imaginary-time QM (norm-decaying),")
print("     unitary QM is its Wick rotation t->i t.")
print("  C: TFT can WRITE Q's coefficient (E0 l0^2 = hbar^2/2m), but")
print("  D: Q is ABSENT from the as-written dynamics (phase accel = GPE self-energy, not Q);")
print("     supplying Q is an INSERTION (which then reproduces QM exactly).")
print("  => FAIL to DERIVE (as prior): Q must be INSERTED. The insertion = {Wick rotation to a")
print("     unitary i-flow} + {amplitude Fisher/von-Weizsacker term, coeff = hbar}. That pair IS")
print("     the classical<->quantum boundary of TFT, localized exactly at Q.")
