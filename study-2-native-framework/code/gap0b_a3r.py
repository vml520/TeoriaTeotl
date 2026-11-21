#!/usr/bin/env python3
"""GAP0B RE-RUN UNDER A3R  (2026-11-15) -- the one A3-dependent NUMBER both Substack papers quote.

WHY: `PAPER_DISCRETE_TIME.md` §3.4 and `PAPER_PLACEHOLDER.md` §3.5 both say "mass is a cycling rate,
0.005% across all eight modes". That figure is GAP0B (2026-10-12, `q137c_gap0b.py`), measured on A3's
SYMMETRIC branch -- and four of those eight modes (Hessian eig 0.125659 = mu^4/h*^2) ARE A3's cosine
gap, which A3R (applied 2026-10-14) removes. The paper hold said: re-derive, do not patch. This is
the re-derivation. Same estimator, same integrator, same amplitude as the original.

A3R exactly as the spec codes it (`a3r_fix.py`, 'A3Rc'):
    V = Vamp(Psi; m^2 - 2 mu^4, lam) + mu^4 ( Tr(Psi^dag Psi) - 1/2 |Tr Psi|^2 )
with m^2 = 1, b = 1, sigma = 0.25, mu^4 = 0.30.

PREDICTIONS, FIXED BEFORE RUNNING (printed below before any measurement):
  P1 CONTROL (known answer). A3, lam = 0: 8 gapped modes, eigs 0.125659 x4 and 15.099408 x4,
     max |measured/predicted - 1| = 0.005%.  If this does not reproduce, NOTHING below is read.
  P2 A3R, lam = 0:    exactly 1 FLAT direction (the global phase, overlap 1 with i*Psi0) + 7 gapped.
  P3 A3R, lam = 0.20: exactly 3 FLAT directions (Q14.16: S^1 x S^2, dim 3) + 5 gapped; vacuum singular
     values c0 -/+ c3 = 0.197354, 1.375030 (Q14.16's c0 = 0.786192, c3 = 0.588838).
  In P2/P3 every GAPPED mode cycles at omega = sqrt(eig/2) to <= 0.01%; every FLAT one does NOT cycle
  (swing/amp < 0.05 -- it sits where it was put).

HAZARD CLAUSE -- what could and could not have come out otherwise:
  * omega^2 = eig/2 for a gapped mode: could NOT (small oscillations + the kinetic normalisation).
    It is a CHECK on the integrator and the normalisation, NOT evidence.
  * the flat/gapped COUNT: a restatement of Q14.16's dimension count from the same Hessian -- NOT
    independent of it.
  * what IS new: the dynamical statement on A3R's own vacuum -- flat directions do not cycle slowly,
    they do not cycle; and the global phase, massive under A3, is one of them.
"""
import math, sys
import numpy as np
from scipy.optimize import minimize as spmin

L = "=" * 100
def hdr(s):
    print(L); print(s); print(L); sys.stdout.flush()

m2_0, bA, sgA, MU4 = 1.0, 1.0, 0.25, 0.30

# ------------------------------------------------------------------------------------------------
# closed-form potentials for 2x2.  v = (Re Psi11, Re Psi12, Re Psi21, Re Psi22, Im ... same order)
# ------------------------------------------------------------------------------------------------
def _amp(v, m2, lam):
    p, r, t, vv, q_, s_, u, w = v
    A11 = p*p + q_*q_ + r*r + s_*s_
    A22 = t*t + u*u + vv*vv + w*w
    A12r = p*t + q_*u + r*vv + s_*w
    A12i = q_*t - p*u + s_*vv - r*w
    T = A11 + A22
    D = A11*A22 - (A12r*A12r + A12i*A12i)
    if D < 0: D = 0.0
    return 0.5*m2*T - bA*(T*T - 2*D) + sgA*(T*T*T - 3*T*D) + lam*T*T, (A11, A22, A12r, A12i, T, D)

def V_A3R(v, lam):
    p, r, t, vv, q_, s_, u, w = v
    Vp, (A11, A22, A12r, A12i, T, D) = _amp(v, m2_0 - 2*MU4, lam)
    return Vp + MU4*(T - 0.5*((p + vv)**2 + (q_ + w)**2))

def V_A3(v, lam):                      # the original GAP0B closed form (the control)
    p, r, t, vv, q_, s_, u, w = v
    Vp, (A11, A22, A12r, A12i, T, D) = _amp(v, m2_0, lam)
    sq = math.sqrt(D)
    if sq < 1e-9: return float("nan")
    c = math.sqrt(T + 2*sq); den = 2*D + sq*T
    tr = (A22 + sq)*p + (A11 + sq)*vv
    tr -= (A12r*t - A12i*u)
    tr -= (A12r*r + A12i*s_)
    return Vp + MU4*(2 - c*tr/den)

# independent reference (matrix form) to validate the closed forms
def Vref(v, lam, which):
    P = (np.asarray(v[:4]) + 1j*np.asarray(v[4:])).reshape(2, 2)
    A = P @ P.conj().T; A = (A + A.conj().T)/2
    h2 = np.clip(np.linalg.eigvalsh(A), 0, None)
    m2 = m2_0 if which == "A3" else m2_0 - 2*MU4
    Vp = 0.5*m2*h2.sum() - bA*(h2**2).sum() + sgA*(h2**3).sum() + lam*h2.sum()**2
    if which == "A3":
        w_, Q = np.linalg.eigh(A); Hinv = Q @ np.diag(1/np.sqrt(w_)) @ Q.conj().T
        return Vp + MU4*(2 - np.real(np.trace(Hinv @ P)))
    return Vp + MU4*(np.real(np.trace(P.conj().T @ P)) - 0.5*abs(np.trace(P))**2)

def gradV(V, v, lam, e=1e-6):
    g = np.empty(8); x = v.copy()
    for i in range(8):
        o = x[i]; x[i] = o + e; a = V(x, lam); x[i] = o - e; b = V(x, lam); x[i] = o
        g[i] = (a - b)/(2*e)
    return g

def hess(V, v, lam, e=2e-4):
    H = np.zeros((8, 8)); x = v.copy()
    for i in range(8):
        for j in range(i, 8):
            def f(si, sj):
                x[:] = v; x[i] += si*e; x[j] += sj*e; return V(x, lam)
            H[i, j] = H[j, i] = (f(1, 1) - f(1, -1) - f(-1, 1) + f(-1, -1))/(4*e*e)
    return H

def evolve(V, v0, direction, lam, amp=1.5e-3, dt=5e-3, T_end=260.0):
    """identical estimator to q137c_gap0b.py, including its NO-CYCLE guard."""
    v = v0 + amp*direction; vd = np.zeros(8)
    a = -0.5*gradV(V, v, lam)
    n = int(T_end/dt); proj = np.empty(n//4 + 1); ts = np.empty(n//4 + 1); m = 0
    for i in range(n):
        vd += 0.5*dt*a; v += dt*vd
        a = -0.5*gradV(V, v, lam); vd += 0.5*dt*a
        if i % 4 == 0:
            proj[m] = np.dot(v - v0, direction); ts[m] = i*dt; m += 1
    proj = proj[:m]; ts = ts[:m]
    if np.ptp(proj) < 0.05*amp:
        return float("nan"), proj
    s = np.sign(proj - proj.mean()); zc = np.where(np.diff(s) != 0)[0]
    if len(zc) < 4: return float("nan"), proj
    return 2*np.pi/(2*(ts[zc[-1]] - ts[zc[0]])/(len(zc) - 1)), proj

def vacuum(V, lam, seed, starts=40):
    rng = np.random.default_rng(seed); best = (1e99, None)
    f = lambda x: float(V(x, lam))
    for _ in range(starts):
        r = spmin(f, rng.standard_normal(8)*1.3, method="L-BFGS-B", options=dict(maxiter=5000))
        r = spmin(f, r.x, method="Nelder-Mead",
                  options=dict(maxiter=20000, xatol=1e-12, fatol=1e-15))
        if np.isfinite(r.fun) and r.fun < best[0]: best = (float(r.fun), r.x.copy())
    v = best[1]
    for _ in range(60):                 # Newton polish on the gapped subspace only
        g = gradV(V, v, lam); H = hess(V, v, lam)
        ev, U = np.linalg.eigh(H); keep = ev > 1e-3
        step = U[:, keep] @ ((U[:, keep].T @ g)/ev[keep])
        v = v - step
        if np.abs(step).max() < 1e-13: break
    return v

FLAT_TOL = 1e-4          # |Hessian eig| below this = flat (gapped eigs are O(0.1 .. 15))
SWING_TOL = 0.05         # the original guard: no cycle if ptp < 0.05*amp
GAP_TOL = 1e-4           # 0.01% -- the pre-committed accuracy for gapped modes

def study(tag, V, lam, v0, n_flat_pred):
    P0 = (v0[:4] + 1j*v0[4:]).reshape(2, 2)
    sv = sorted(np.linalg.svd(P0, compute_uv=False))
    g0 = np.abs(gradV(V, v0, lam)).max()
    print(f"  vacuum singular values = ({sv[0]:.6f}, {sv[1]:.6f})   V = {V(v0, lam):+.9f}"
          f"   max|grad V| = {g0:.2e}")
    ev, evec = np.linalg.eigh(hess(V, v0, lam))
    glob = np.concatenate([(1j*P0).real.ravel(), (1j*P0).imag.ravel()]); glob /= np.linalg.norm(glob)
    amp = 1.5e-3
    print(f"\n  {'mode':>4s} {'Hessian eig':>13s} {'class':>7s} {'PREDICTED w':>12s} {'MEASURED w':>12s}"
          f" {'ratio':>9s} {'swing/amp':>10s} {'sits at':>11s} {'|ovl phase|':>12s}")
    gap_err = []; flat_ok = []; nflat = 0; phase_in_flat = 0.0
    for i in range(8):
        flat = abs(ev[i]) < FLAT_TOL
        wp = math.sqrt(max(ev[i], 0)/2)
        wm, proj = evolve(V, v0, evec[:, i], lam, amp=amp)
        ov = abs(float(np.dot(evec[:, i], glob)))
        sw = np.ptp(proj)/amp
        if flat:
            nflat += 1; phase_in_flat += ov*ov
            flat_ok.append(math.isnan(wm) and sw < SWING_TOL)
            wtxt = "NO CYCLE" if math.isnan(wm) else f"{wm:.6f}"
            print(f"  {i+1:4d} {ev[i]:13.3e} {'FLAT':>7s} {wp:12.6f} {wtxt:>12s} {'--':>9s}"
                  f" {sw:10.2e} {proj.mean():11.3e} {ov:12.6f}")
        else:
            r = wm/wp if (wp > 0 and not math.isnan(wm)) else float("nan")
            gap_err.append(abs(r - 1) if not math.isnan(r) else float("inf"))
            print(f"  {i+1:4d} {ev[i]:13.6f} {'GAPPED':>7s} {wp:12.6f} {wm:12.6f} {r:9.5f}"
                  f" {sw:10.2e} {proj.mean():11.3e} {ov:12.6f}")
    err = max(gap_err) if gap_err else float("nan")
    ok_count = (nflat == n_flat_pred)
    ok_gap = bool(gap_err) and err <= GAP_TOL
    ok_flat = all(flat_ok)
    print(f"\n  flat directions: {nflat} (pre-committed {n_flat_pred})  ->  "
          f"{'AS PRE-COMMITTED' if ok_count else 'NOT AS PRE-COMMITTED'}")
    print(f"  gapped modes: {len(gap_err)},  max |MEASURED/PREDICTED - 1| = {err*100:.4f}%"
          f"  (gate {GAP_TOL*100:.2f}%)  ->  {'within gate' if ok_gap else 'OUTSIDE GATE'}")
    if nflat:
        print(f"  every flat direction refuses to cycle (swing/amp < {SWING_TOL}): "
              f"{'yes' if ok_flat else 'NO'}")
        print(f"  weight of the global phase i*Psi0 inside the flat subspace = {phase_in_flat:.6f}")
    return dict(tag=tag, nflat=nflat, ngap=len(gap_err), err=err, ok_count=ok_count,
                ok_gap=ok_gap, ok_flat=ok_flat, sv=sv, phase_in_flat=phase_in_flat, ev=ev)

# ================================================================================================
hdr("PREDICTIONS (fixed before any measurement -- see the docstring)")
print("  P1 control A3  lam=0   : 8 gapped (0.125659 x4, 15.099408 x4), max err 0.005%")
print("  P2 A3R         lam=0   : 1 flat (the global phase) + 7 gapped")
print("  P3 A3R         lam=0.20: 3 flat + 5 gapped; singular values (0.197354, 1.375030)")
print("  gapped => omega = sqrt(eig/2) to <= 0.01%;  flat => NO CYCLE")

hdr("CLOSED FORMS vs THE MATRIX DEFINITION  (300 random configurations each)")
rng = np.random.default_rng(7)
X = rng.standard_normal((300, 8))*1.1
dR = max(abs(V_A3R(x, 0.2) - Vref(x, 0.2, "A3R")) for x in X)
dA = max(abs(V_A3(x, 0.2) - Vref(x, 0.2, "A3")) for x in X)
print(f"  A3R: max |closed - matrix| = {dR:.3e}      A3: max |closed - matrix| = {dA:.3e}")
assert dR < 1e-10 and dA < 1e-9, "closed form disagrees with the matrix definition"

hdr("P1  CONTROL -- A3, lam = 0, symmetric branch.  KNOWN ANSWER: 8 gapped, 0.005%")
from scipy.optimize import minimize_scalar
hsA = minimize_scalar(lambda h: 0.5*h*h - h**4 + sgA*h**6, bounds=(0.5, 3.0),
                      method="bounded", options=dict(xatol=1e-13)).x
P0A = (hsA*np.eye(2)).astype(complex)
v0A = np.concatenate([P0A.real.ravel(), P0A.imag.ravel()])
c = study("A3 control", V_A3, 0.0, v0A, 0)
eig_ok = (np.allclose(c["ev"][:4], 0.125659, atol=2e-5) and np.allclose(c["ev"][4:], 15.099408, atol=2e-4))
ctrl_ok = c["ok_count"] and eig_ok and abs(c["err"]*100 - 0.005) < 0.0015
print(f"  control eigenvalues match GAP0B's (0.125659 x4, 15.099408 x4): {'yes' if eig_ok else 'NO'}")
print(f"  CONTROL {'REPRODUCES GAP0B' if ctrl_ok else 'DOES NOT REPRODUCE GAP0B -- STOP, read nothing below'}")
if not ctrl_ok:
    sys.exit(1)

hdr("P2  A3R, lam = 0")
vR0 = vacuum(V_A3R, 0.0, seed=11)
r0 = study("A3R lam=0", V_A3R, 0.0, vR0, 1)

hdr("P3  A3R, lam = 0.20   (Q14.16's manifold: S^1 x S^2, dim 3)")
vR2 = vacuum(V_A3R, 0.20, seed=12)
r2 = study("A3R lam=0.20", V_A3R, 0.20, vR2, 3)
sv_ok = abs(r2["sv"][0] - 0.197354) < 5e-5 and abs(r2["sv"][1] - 1.375030) < 5e-5
print(f"  singular values vs Q14.16's c0 -/+ c3 = (0.197354, 1.375030): "
      f"{'reproduced' if sv_ok else 'NOT reproduced'}")

hdr("SUMMARY")
print(f"  {'case':14s} {'flat':>5s} {'gapped':>7s} {'max err %':>10s} {'count':>18s} {'gate':>12s} {'flat: no cycle':>15s}")
for r in (c, r0, r2):
    print(f"  {r['tag']:14s} {r['nflat']:5d} {r['ngap']:7d} {r['err']*100:10.4f} "
          f"{('as pre-committed' if r['ok_count'] else 'NOT'):>18s} "
          f"{('within' if r['ok_gap'] else 'OUTSIDE'):>12s} "
          f"{('n/a' if r['nflat'] == 0 else ('yes' if r['ok_flat'] else 'NO')):>15s}")
allok = all(r["ok_count"] and r["ok_gap"] and r["ok_flat"] for r in (r0, r2)) and sv_ok
print(f"\n  A3R predictions P2 + P3: {'ALL AS PRE-COMMITTED' if allok else 'AT LEAST ONE MISS -- see rows'}")
print("  reading: under A3R a gapped mode's mass IS its cycling rate, and the global phase -- massive")
print("  under A3 -- no longer cycles at all. 'All eight modes' was an A3 statement.")
