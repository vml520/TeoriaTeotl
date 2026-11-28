#!/usr/bin/env python3
"""D4, route 5 -- the size of the cell near a concentration of turning: how far the field's signals travel per tick there (space),
and the local clock's rate (time), against far away.

Pre-registration: ../preregs/D4_route5_prereg.md (registered 2026-11-28, before this script).
Route 1's field (A3A rank-1 clock direction, lam = 0.20, eps = 1/20, vacuum turning 0.02 rad per tick, moving-law stencil) on a line, with a
slab well; the signal is the phase mode, read as the difference of twin runs (with / without a small phase bump).
Standalone. Runtime: under a minute.

RUN NOTE (2026-11-28, after the run of record; code unchanged): CONTROL C1 FAILED -- the vacuum segment speeds spread 4.68% (registered
  < 1%), so NOTHING from this run is read. Two measurement flaws: (1) peak-picking on a 40-l0-wide signal across 10-l0 segments gives
  0.65-tick timing scatter; (2) in this 1D line the background never settled -- every detector, the farthest included, ran +0.5% / +0.9%
  fast (a global transient: the well draws turning from the whole line), so the clock-rate reading is void. Not counted: the total delay
  (-1.03 / -1.62 ticks) is close to the stretched prediction (-1.0 / -1.4). Re-registered as route 5b (d4_cell2.py).
"""
import numpy as np

EPS, LAM, W0 = 1 / 20, 0.20, 0.02
DX, X, XC, SP, RW = 1.5, 1800.0, 900.0, 200.0, 20.0
T_ON, T_SETTLE, T_RUN = 500, 20500, 1400
ETA, WP, XS = 1e-4, 40.0, 900.0 - 400.0
DETS = np.array([-300, -200, -120, -80, -50, -30, -20, -10, 0, 10, 20, 30, 50, 80, 120, 200, 300], float)

x = np.arange(0, int(X / DX) + 1) * DX
gam = 0.05 * np.clip(np.maximum((SP - x) / SP, (x - (X - SP)) / SP), 0, 1) ** 2
Vp = lambda xx: EPS ** 2 * (0.5 - 2 * (1 - LAM) * xx + 0.75 * xx ** 2)
Vpp = lambda xx: EPS ** 2 * (-2 * (1 - LAM) + 1.5 * xx)


def vacuum_x0():
    t = 4 * np.sin(W0 / 2) ** 2
    a, b, c = 0.75 * EPS ** 2, -2 * (1 - LAM) * EPS ** 2, 0.5 * EPS ** 2 - t
    return (-b + np.sqrt(b * b - 4 * a * c)) / (2 * a)


X0 = vacuum_x0(); A0 = np.sqrt(X0)
vac = lambda n: A0 * np.exp(1j * W0 * n)
didx = np.array([int(np.argmin(np.abs(x - (XC + d)))) for d in DETS])


def step(u, up, n, U):
    lap = np.empty_like(u)
    lap[1:-1] = (u[2:] - 2 * u[1:-1] + u[:-2]) / DX ** 2
    lap[0] = (vac(n) - 2 * u[0] + u[1]) / DX ** 2
    lap[-1] = (u[-2] - 2 * u[-1] + vac(n)) / DX ** 2
    un = 2 * u - up + lap - (Vp(np.abs(u) ** 2) - U) * u
    return un - gam * (un - vac(n + 1))


def experiment(U0):
    well = U0 * EPS ** 2 * 0.5 * (1 - np.tanh((np.abs(x - XC) - RW) / 2.0))
    up = vac(-1) * np.ones_like(x); u = vac(0) * np.ones_like(x)
    for n in range(T_SETTLE):
        u, up = step(u, up, n, well * min(1.0, n / T_ON)), u
    g = np.exp(-((x - XS) ** 2) / (2 * WP ** 2))
    uA, upA = u * (1 + 1j * ETA * g), up * (1 + 1j * ETA * g)
    uB, upB = u.copy(), up.copy()
    sig = np.zeros((T_RUN, len(didx))); rate = np.zeros(len(didx))
    for k in range(T_RUN):
        n = T_SETTLE + k
        uA, upA = step(uA, upA, n, well), uA
        uB_new = step(uB, upB, n, well)
        rate += np.angle(uB_new[didx] * np.conj(uB[didx]))
        uB, upB = uB_new, uB
        sig[k] = np.abs(np.imag((uA[didx] - uB[didx]) / uB[didx]))
    arr = np.empty(len(didx))
    for j in range(len(didx)):
        k = int(np.argmax(sig[:, j])); k = min(max(k, 1), T_RUN - 2)
        y0, y1, y2 = sig[k - 1, j], sig[k, j], sig[k + 1, j]
        den = y0 - 2 * y1 + y2
        arr[j] = k + (0.5 * (y0 - y2) / den if den != 0 else 0.0)
    amp_in = float(np.abs(u[np.argmin(np.abs(x - XC))]))
    return arr, rate / T_RUN, amp_in


def main():
    print("D4 route 5.  Prereg: preregs/D4_route5_prereg.md\n")
    M2 = 2 * X0 * Vpp(X0); cs_pred = np.sqrt(M2 / (M2 + 4 * W0 ** 2))
    tv, rv, _ = experiment(0.0)
    dxs = np.diff(DETS); vv = dxs / np.diff(tv)
    spread = float(vv.std() / vv.mean()); c1 = spread < 0.01 and abs(vv.mean() / cs_pred - 1) < 0.02
    print(f"vacuum: x0 = {X0:.5f}; predicted phase-mode speed c_s = {cs_pred:.4f}; measured segment speeds mean {vv.mean():.4f}, "
          f"spread {100 * spread:.2f}% -> C1 {'pass' if c1 else 'FAIL'}")
    scatter = float(np.std(np.diff(tv) - dxs / vv.mean()))
    print(f"vacuum timing scatter per segment: {scatter:.4f} ticks\n")
    centers = 0.5 * (DETS[1:] + DETS[:-1])
    for U0 in (0.5, 1.0):
        ts, rs, amp = experiment(U0)
        vs = dxs / np.diff(ts); n_idx = vv / vs
        xin = amp ** 2; M2i = 2 * xin * Vpp(xin); cs_in = np.sqrt(M2i / (M2i + 4 * W0 ** 2))
        delay = float(ts[-1] - tv[-1])
        inside = np.abs(centers) < RW; far = np.abs(centers) > 48
        n_in = float(n_idx[inside].mean()); n_far = float(n_idx[far].mean())
        ratio = (n_far - 1) / (n_in - 1) if n_in != 1 else float("nan")
        drate = rs / rv - 1
        if abs(n_in - 1) * 2 * RW / vv.mean() < 5 * scatter and abs(delay) < 5 * scatter:
            kind = "NONE"
        else:
            kind = "SQUEEZED" if (n_in > 1 and delay > 5 * scatter) else "STRETCHED" if n_in < 1 else "mixed"
        rng = "LONG-RANGE" if (kind != "NONE" and np.isfinite(ratio) and ratio >= 0.10) else "LOCAL"
        dr_in = float(drate[np.abs(DETS) <= 10].mean())
        ident = kind == "SQUEEZED" and abs(-dr_in - (n_in - 1)) <= 0.2 * abs(n_in - 1)
        print(f"U0 = {U0}: amplitude at the centre {amp:.5f} (vacuum {A0:.5f}); predicted c_s inside {cs_in:.4f} "
              f"(n_pred {cs_pred / cs_in:.4f})")
        print("   index n by segment (centre, n): " + ", ".join(f"{c:+.0f}:{v:.4f}" for c, v in zip(centers, n_idx)))
        print(f"   n inside {n_in:.4f}; n beyond 48 l0 {n_far:.5f}; (n_far - 1)/(n_in - 1) = {ratio:+.3f}")
        print(f"   total delay at x_c + 300: {delay:+.3f} ticks (vacuum timing scatter {scatter:.4f})")
        print(f"   the clock's rate (time size) near the centre: {dr_in:+.3e} relative to the vacuum; at the detectors: "
              + ", ".join(f"{v:+.1e}" for v in drate))
        print(f"   -> {kind}, {rng}; V. Luna's identity {'HOLDS' if ident else 'FAILS'}\n")
    print(f"CONTROL C1: {'pass' if c1 else 'FAIL -- nothing above is read'}")


if __name__ == "__main__":
    main()
