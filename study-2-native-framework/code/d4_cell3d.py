#!/usr/bin/env python3
"""D4, route 6 -- both sizes of the cell near a concentration, in three dimensions: the space size from a spherical phase shell passing
through the centre (delays by cross-correlation against vacuum twins), and the time size from the settled clock's rate.

Pre-registration: ../preregs/D4_route6_prereg.md (registered 2026-11-28, before this script).
Route 1's field and grid (d4_rate.py, imported unchanged). Runtime: about two minutes.

RUN NOTE (2026-11-28, after the run of record; code unchanged): C1 passes (spread 0.86%). As registered: U0 = 0.5 SQUEEZED, LOCAL (core
  n - 1 = +0.0044, two-way delay +0.56 ticks; shells beyond 100 l0 |n - 1| < 1e-5), C2 pass, identity FAILS; U0 = 1.0 SQUEEZED, LOCAL (+0.0099,
  +1.26 ticks), C2 FAIL. POST HOC (d4_cell3d_diag.py): (1) the time readings are a SNAPSHOT of a background oscillation -- in 800-tick
  windows the clock's rate at r = 5 changes sign 15 times in 20, sd 1.15e-5, mean -1.1e-8 over 16,000 ticks: the rate is UNCHANGED (locked);
  (2) the "squeeze" is a delay acquired at the centre (centroid +0.66 ticks, constant outbound from r = 60 to 300; shape similarity 0.99984;
  the cross-correlation lags drift, an estimator bias), with the signal's wavelength longer than the concentration (kR ~ 0.8): a
  wave-scattering delay at the focus, not a resolved cell size -- and opposite to route 5b's planar crossing (an advance).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d4_rate as d  # noqa: E402

T_SETTLE, T_RUN, ETA, WP, RS = 80000, 800, 1e-4, 25.0, 400.0
DETS = [300.0, 200.0, 100.0, 60.0]
CLOCKS = [5.0, 30.0, 60.0, 100.0, 300.0]
r = d.r
di = {R: int(np.argmin(np.abs(r - R))) for R in DETS + CLOCKS}


def step(u, up, n, U):
    lap = np.empty_like(u)
    lap[1:-1] = (u[2:] - 2 * u[1:-1] + u[:-2]) / d.DR ** 2
    lap[0] = (u[1] - 2 * u[0]) / d.DR ** 2
    lap[-1] = (r[-1] * d.A0 * np.exp(1j * d.W0 * n) - 2 * u[-1] + u[-2]) / d.DR ** 2
    un = 2 * u - up + lap - (d.Vp(np.abs(u / r) ** 2) - U) * u
    return un - d.gam * (un - r * d.A0 * np.exp(1j * d.W0 * (n + 1)))


def experiment(U0):
    w = U0 * d.EPS ** 2 * 0.5 * (1 - np.tanh((r - d.R_SRC) / 2.0))
    up = r * d.A0 * np.exp(-1j * d.W0); u = r * d.A0 + 0j
    for n in range(T_SETTLE):
        u, up = step(u, up, n, w * min(1.0, n / d.T_ON)), u
    g = np.exp(-((r - RS) ** 2) / (2 * WP ** 2))
    uA, upA = u * (1 + 1j * ETA * g), up * (1 + 1j * ETA * g)
    uB, upB = u.copy(), up.copy()
    idx = [di[R] for R in DETS]; cidx = [di[R] for R in CLOCKS]
    sig = np.zeros((T_RUN, len(idx))); rate = np.zeros(len(cidx))
    for k in range(T_RUN):
        n = T_SETTLE + k
        uA, upA = step(uA, upA, n, w), uA
        uBn = step(uB, upB, n, w)
        rate += np.angle(uBn[cidx] * np.conj(uB[cidx]))
        uB, upB = uBn, uB
        sig[k] = np.imag((uA[idx] - uB[idx]) / uB[idx])
    return sig, rate / T_RUN


def window(R, inbound, c=0.938, half=60):
    t = (RS - R) / c if inbound else (RS + R) / c
    return int(max(0, t - half)), int(min(T_RUN, t + half))


def lag(a, b, maxlag=20):
    lags = np.arange(-maxlag, maxlag + 1)
    cc = np.array([np.sum(a[max(0, L):len(a) + min(0, L)] * b[max(0, -L):len(b) - max(0, L)]) for L in lags])
    k = int(np.argmax(cc)); k = min(max(k, 1), len(lags) - 2)
    y0, y1, y2 = cc[k - 1], cc[k], cc[k + 1]; den = y0 - 2 * y1 + y2
    return float(lags[k] + (0.5 * (y0 - y2) / den if den != 0 else 0.0))


def centroid(s, lo, hi):
    w = s[lo:hi] ** 2; t = np.arange(lo, hi)
    return float((t * w).sum() / w.sum())


def main():
    print("D4 route 6.  Prereg: preregs/D4_route6_prereg.md\n")
    M2 = 2 * d.X0 * d.Vpp(d.X0); cs = np.sqrt(M2 / (M2 + 4 * d.W0 ** 2))
    sv, rv = experiment(0.0)
    tin = {R: centroid(sv[:, j], *window(R, True)) for j, R in enumerate(DETS)}
    seg = [(300.0, 200.0), (200.0, 100.0), (100.0, 60.0)]
    vs = [(a - b) / (tin[b] - tin[a]) for a, b in seg]
    vm = float(np.mean(vs)); spread = float(np.std(vs) / vm)
    c1 = spread < 0.01 and abs(vm / cs - 1) < 0.02
    print(f"C1 vacuum inbound speeds " + ", ".join(f"{v:.4f}" for v in vs) + f" (spread {100 * spread:.2f}%), predicted {cs:.4f} "
          f"-> {'pass' if c1 else 'FAIL'}\n")
    for U0 in (0.5, 1.0):
        ss, rs = experiment(U0)
        din, dout = {}, {}
        for j, R in enumerate(DETS):
            lo, hi = window(R, True); din[R] = lag(ss[lo:hi, j], sv[lo:hi, j])
            lo, hi = window(R, False); dout[R] = lag(ss[lo:hi, j], sv[lo:hi, j])
        shells = {f"[{int(b)},{int(a)}]": (din[b] - din[a]) * vm / (a - b) for a, b in seg}
        ncore1 = (dout[60.0] - din[60.0]) * vm / 120.0; two_way = dout[60.0] - din[60.0]
        drate = rs / rv - 1
        c2 = abs(drate[-1]) < 1e-5
        kind = "SQUEEZED" if (ncore1 > 0 and two_way > 0.02) else "STRETCHED" if (ncore1 < 0 and two_way < -0.02) else "NONE"
        rng = "LONG-RANGE" if (kind != "NONE" and abs(shells["[100,200]"]) >= 0.10 * abs(ncore1)) else "LOCAL"
        ident = c2 and kind == "SQUEEZED" and abs(-drate[0] - ncore1) <= 0.2 * abs(ncore1)
        print(f"U0 = {U0}:")
        print(f"   delays against vacuum, inbound: " + ", ".join(f"{int(R)}:{din[R]:+.4f}" for R in DETS)
              + "; outbound: " + ", ".join(f"{int(R)}:{dout[R]:+.4f}" for R in DETS))
        print(f"   space size: core n - 1 = {ncore1:+.5f} (two-way delay through the centre {two_way:+.4f} ticks); shells n - 1: "
              + ", ".join(f"{k} {v:+.6f}" for k, v in shells.items()))
        print(f"   time size: clock's rate change at r = " + ", ".join(f"{int(R)}: {v:+.2e}" for R, v in zip(CLOCKS, drate))
              + f"; C2 (r = 300 within 1e-5) {'pass' if c2 else 'FAIL'}")
        print(f"   -> space {kind}, {rng}; V. Luna's identity {'HOLDS' if ident else 'FAILS' if c2 else 'not testable (C2 failed)'}\n")
    print(f"CONTROL C1: {'pass' if c1 else 'FAIL -- nothing above is read'}")


if __name__ == "__main__":
    main()
