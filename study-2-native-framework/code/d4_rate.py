#!/usr/bin/env python3
"""D4, route 1 -- does a concentration of turning slow the clocks (the field's local phase) around it, as 1/r?

Pre-registration: ../preregs/D4_prereg.md (registered 2026-11-26, before this script).
The clock direction of the frame variant's field (rank-1 branch, A3A at lam = 0.20), spherically symmetric, on the moving law's
three-point stencil (one step per tick), u = r psi, dr = 1.5 l0, absorbing layer beyond r = 1200 held at the turning vacuum.
Standalone. Runtime: about a minute.

RUN NOTE (2026-11-26, after the run of record; code unchanged):
  Controls pass: C1 slope -1.0000; C2 amplitude decay k = 0.10458 / 0.10702 vs 0.10829 predicted (range 9.2 l0). Floor 1.8e-10.
  VERDICT FAIL at both strengths: the rate differences over r 40-400 have log-log slope -0.74 / -0.77, not -1 +- 0.15.
  ⚠ The registered REASON ("rates lock: uniform within 10 x floor") was NOT shown in this run: the window held differences of
    2.6e-6 / 5.1e-6 (14,000 / 28,000 x floor), slower inside. d4_rate_diag.py (post hoc) shows they are a SLOSHING TRANSIENT: the
    sign alternates between 4,000-tick windows (+3.8e-6 at 8k, -3.9e-6 at 12k, +0.9e-6 at 32k) and decays inside to 1.2e-7 by 80k,
    with the well filled by 4k. 20,000 ticks was too short to reach the locked state. Unexplained: at r = 400 a residue of ~7e-7
    keeps one sign from 48k to 80k ticks.
"""
import numpy as np

EPS, LAM = 1 / 20, 0.20
W0 = 0.02
DR, RMAX, RS = 1.5, 1500.0, 1200.0
R_SRC, T_TOT, T_AVG, T_ON = 20.0, 20000, 4000, 500

Vp = lambda x: EPS ** 2 * (0.5 - 2 * (1 - LAM) * x + 0.75 * x ** 2)        # dV/dx
Vpp = lambda x: EPS ** 2 * (-2 * (1 - LAM) + 1.5 * x)                       # d2V/dx2


def vacuum_x0():
    target = 4 * np.sin(W0 / 2) ** 2                                         # exact discrete turning relation
    a, b, c = 0.75 * EPS ** 2, -2 * (1 - LAM) * EPS ** 2, 0.5 * EPS ** 2 - target
    return (-b + np.sqrt(b * b - 4 * a * c)) / (2 * a)                       # the stable (larger) root


r = np.arange(1, int(RMAX / DR) + 1) * DR                                    # r_j = j dr, j >= 1 (u_0 = 0)
X0 = vacuum_x0(); A0 = np.sqrt(X0)
gam = np.clip((r - RS) / (RMAX - RS), 0, 1) ** 2 * 0.05


def run(U0):
    w = 0.5 * (1 - np.tanh((r - R_SRC) / 2.0))
    u_prev = r * A0 * np.exp(-1j * W0); u = r * A0 + 0j
    acc = np.zeros_like(r); c = 0
    for n in range(T_TOT):
        s = min(1.0, n / T_ON)
        psi = u / r
        lap = np.empty_like(u)
        lap[1:-1] = (u[2:] - 2 * u[1:-1] + u[:-2]) / DR ** 2
        lap[0] = (u[1] - 2 * u[0]) / DR ** 2                                  # u_0 = 0
        lap[-1] = (r[-1] * A0 * np.exp(1j * W0 * n) - 2 * u[-1] + u[-2]) / DR ** 2
        force = lap - (Vp(np.abs(psi) ** 2) - U0 * EPS ** 2 * s * w) * u
        u_new = 2 * u - u_prev + force
        u_new -= gam * (u_new - r * A0 * np.exp(1j * W0 * (n + 1)))
        if n >= T_TOT - T_AVG:
            acc += np.angle(u_new * np.conj(u)); c += 1
        u_prev, u = u, u_new
    return acc / c, np.abs(u / r)


def control_C1():
    # static radial Poisson, d2u/dr2 = -r s(r), same discretisation, u_0 = 0 and u'(far) = phi_inf (phi -> 0 at infinity via u -> const)
    n = len(r); src = np.exp(-(r / 10.0) ** 2)
    M = (np.diag(-2 * np.ones(n)) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)) / DR ** 2
    M[-1, -2] = 2 / DR ** 2                                                  # u'(RMAX) = 0: phi = u/r ~ Q/r outside the source
    u = np.linalg.solve(M, -r * src); phi = u / r
    sel = (r >= 40) & (r <= 400)
    return float(np.polyfit(np.log(r[sel]), np.log(np.abs(phi[sel])), 1)[0])


def main():
    print("D4 route 1.  Prereg: preregs/D4_prereg.md\n")
    m2 = 2 * X0 * Vpp(X0); k_pred = np.arccosh(1 + m2 * DR ** 2 / 2) / DR
    print(f"vacuum: x0 = {X0:.6f} (amplitude {A0:.6f}), turning {W0} rad per tick; static amplitude mass m_s = {np.sqrt(m2):.5f}, "
          f"discrete decay rate k = {k_pred:.5f} per l0 (range {1 / k_pred:.2f} l0)\n")
    s1 = control_C1(); c1 = abs(s1 + 1) <= 0.02
    print(f"C1 harness (static Poisson, log-log slope over r 40-400): {s1:.4f} (must be -1 +- 0.02) -> {'pass' if c1 else 'FAIL'}")
    w_ctl, a_ctl = run(0.0)
    floor = float(np.max(np.abs(w_ctl[(r >= 5) & (r <= 1000)] / W0 - 1)))
    print(f"floor (no source): max |omega/omega0 - 1| over r 5-1000 = {floor:.3e}\n")
    ok = c1
    for U0 in (0.5, 1.0):
        w, a = run(U0)
        dw = w / W0 - 1; da = a - A0
        sel = (r >= R_SRC + 10) & (r <= R_SRC + 50)
        k_fit = -float(np.polyfit(r[sel], np.log(np.abs(da[sel] * r[sel])), 1)[0])
        c2 = abs(k_fit / k_pred - 1) <= 0.05
        if U0 == 0.5:
            ok &= c2
        far = (r >= 40) & (r <= 400)
        above = np.abs(dw[far]) > 10 * floor
        slope_w = float(np.polyfit(np.log(r[far][above]), np.log(np.abs(dw[far][above])), 1)[0]) if above.sum() > 10 else float("nan")
        inside = float(np.mean(dw[r < R_SRC - 3]))
        slower = float(np.mean(dw[far])) < 0
        print(f"U0 = {U0}:")
        print(f"   G1 the clocks' rate: |omega/omega0 - 1| max over r 40-400 = {np.max(np.abs(dw[far])):.3e} ({np.max(np.abs(dw[far])) / floor:.1f} x floor); "
              f"inside the concentration {inside:+.3e}; points above 10 x floor: {int(above.sum())} of {int(far.sum())}; "
              f"log-log slope {slope_w:.3f}")
        print(f"   G2 the amplitude: inside {a[r < R_SRC - 3].mean():.5f} vs vacuum {A0:.5f}; decay rate outside k = {k_fit:.5f} vs predicted "
              f"{k_pred:.5f} (C2: {'pass' if c2 else 'FAIL'}); |amplitude change| at r = 60 / 120 / 240: "
              + " / ".join(f"{abs(da[np.argmin(abs(r - x))]):.2e}" for x in (60, 120, 240)))
        passed = above.sum() > 10 and slower and abs(slope_w + 1) <= 0.15
        print(f"   -> {'PASS: a rate profile drawn from the turning' if passed else 'FAIL'}\n")
    print(f"CONTROLS: {'pass' if ok else 'A CONTROL FAILS -- nothing is read'}")


if __name__ == "__main__":
    main()
