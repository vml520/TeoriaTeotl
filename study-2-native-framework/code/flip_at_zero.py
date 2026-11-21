"""flip_at_zero.py — the Dzhanibekov flip, measured (2026-11-21).

Written to give the time essay's "flip at zero" numbers a script; they were first computed inline
(RESULTS, 2026-11-16, "FLIP AT ZERO"). Textbook mechanics (Euler 1765) — a CONTROL-grade check, not
evidence for TFT: any rigid body with three different moments of inertia does this.

Setup: free rigid body, moments I = (1, 2, 3), |L| = 1, started near the intermediate axis with its
energy 1e-9 (relative) above the separatrix. Integrates the body-frame angular momentum L_b (Euler's
equations) together with the orientation R, so the space-frame angular momentum R·L_b can be watched.

Predicted before running (from the 2026-11-16 inline check):
  P1  the space-frame angular momentum stays constant through the flip (to integrator precision, ~1e-12)
  P2  the body's middle-axis reading goes from +1 to -1
  P3  about the flip instant t0 the middle reading is ODD and the other two are EVEN (limited by the
      1e-9 offset and the time grid)
  P4  the middle reading follows -tanh(lambda (t - t0)), lambda = sqrt((1/I1-1/I2)(1/I2-1/I3)),
      to a few parts in 10^4
Needs numpy and scipy. Runs in a few seconds.
"""
import numpy as np
from scipy.integrate import solve_ivp

I = np.array([1.0, 2.0, 3.0])
lam = np.sqrt((1/I[0] - 1/I[1]) * (1/I[1] - 1/I[2]))

# start: energy 1e-9 (relative) above the separatrix, near the intermediate axis
E_sep = 1 / (2 * I[1])
L1 = 1e-4
L3 = np.sqrt(12 * (0.25 * L1**2 - 1e-9 * E_sep))     # E - E_sep = L1^2/4 - L3^2/12 for I = (1,2,3)
L2 = np.sqrt(1 - L1**2 - L3**2)
Lb0 = np.array([L1, L2, L3])
E0 = 0.5 * np.sum(Lb0**2 / I)

def rhs(t, y):
    Lb = y[:3]; R = y[3:].reshape(3, 3)
    w = Lb / I
    dL = np.cross(Lb, w)                               # body frame: dL/dt = L x w
    W = np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]])
    return np.concatenate([dL, (R @ W).ravel()])      # dR/dt = R [w]x

y0 = np.concatenate([Lb0, np.eye(3).ravel()])
T = 160.0
sol = solve_ivp(rhs, (0, T), y0, method="DOP853", rtol=1e-13, atol=1e-14, dense_output=True)
t = np.linspace(0, T, 160001)
Y = sol.sol(t)
Lb = Y[:3]
R = Y[3:].reshape(3, 3, -1)
Ls = np.einsum("ijt,jt->it", R, Lb)

print(f"I = {I.tolist()},  lambda = {lam:.6f},  start E - E_sep = {E0 - E_sep:.3e} (relative {(E0-E_sep)/E_sep:.1e})")
drift = np.max(np.linalg.norm(Ls - Ls[:, :1], axis=0))
print(f"P1  space-frame L: max |L(t) - L(0)| over the run = {drift:.2e}")

i0 = np.argmax(Lb[1] < 0)                              # first sign change of the middle reading
j = i0 - 1
t0 = t[j] - Lb[1, j] * (t[i0] - t[j]) / (Lb[1, i0] - Lb[1, j])
print(f"P2  middle reading: {Lb[1,0]:+.4f} at t=0  ->  {Lb[1, np.argmin(Lb[1])]:+.4f} after the flip (t0 = {t0:.4f})")

tau = np.linspace(0, 4 / lam, 2001)
p = sol.sol(t0 + tau)[:3]; m = sol.sol(t0 - tau)[:3]
odd = np.max(np.abs(p[1] + m[1]))
even = max(np.max(np.abs(p[0] - m[0])), np.max(np.abs(p[2] - m[2])))
print(f"P3  middle reading odd about t0: max|L2(t0+s) + L2(t0-s)| = {odd:.1e};"
      f"  other two even: max|Lk(t0+s) - Lk(t0-s)| = {even:.1e}")

s = np.linspace(-4 / lam, 4 / lam, 4001)
fit = np.max(np.abs(sol.sol(t0 + s)[1] + np.tanh(lam * s)))
print(f"P4  middle reading vs -tanh(lambda (t - t0)) over |t - t0| <= 4/lambda: max residual = {fit:.1e}")
