#!/usr/bin/env python3
"""D4, route 5b -- the size of the cell near a concentration, measured properly: per-detector delays by cross-correlation against the
vacuum, long segments only, and a settled background (100,000 ticks, control C2 on the far clocks' rate).

Pre-registration: ../preregs/D4_route5b_prereg.md (registered 2026-11-28, before this script).
Route 5's field, signal and geometry (d4_cell.py, imported unchanged); only the measurement differs.
Runtime: a few minutes.

RUN NOTE (2026-11-28, after the run of record; code unchanged): C1 PASSES (vacuum segment speeds 0.9411 / 0.9342 / 0.9410, spread 0.35%;
  predicted 0.9382). SPACE SIZE: STRETCHED, LOCAL at both strengths -- total delay across [-300, +300] -1.115 / -1.798 ticks (predicted
  -1.0 / -1.4: signals cross the concentration FASTER); slab index 0.953 / 0.918 (predicted 0.977 / 0.967; the delays at the slab edges
  are disturbed by reflection, so the slab-segment magnitude is uncertain); far shell n - 1 = +0.0021 / +0.0029, under 5% of the inside
  value (LOCAL). C2 FAILS: after 100,000 ticks the whole line still turns +4.7e-3 / +8.9e-3 fast, far ends included (the concentration
  shifts the 1D line's common rate), so the clock-rate (time size) reading is VOID and the identity untestable here; the same global
  offset slightly contaminates the far-shell index.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d4_cell as c  # noqa: E402

T_SETTLE = 100000
DETS = np.array([-300, -100, -50, -20, 20, 50, 100, 300], float)
didx = np.array([int(np.argmin(np.abs(c.x - (c.XC + d)))) for d in DETS])


def experiment(U0):
    well = U0 * c.EPS ** 2 * 0.5 * (1 - np.tanh((np.abs(c.x - c.XC) - c.RW) / 2.0))
    up = c.vac(-1) * np.ones_like(c.x); u = c.vac(0) * np.ones_like(c.x)
    for n in range(T_SETTLE):
        u, up = c.step(u, up, n, well * min(1.0, n / c.T_ON)), u
    g = np.exp(-((c.x - c.XS) ** 2) / (2 * c.WP ** 2))
    uA, upA = u * (1 + 1j * c.ETA * g), up * (1 + 1j * c.ETA * g)
    uB, upB = u.copy(), up.copy()
    sig = np.zeros((c.T_RUN, len(didx))); rate = np.zeros(len(didx))
    for k in range(c.T_RUN):
        n = T_SETTLE + k
        uA, upA = c.step(uA, upA, n, well), uA
        uB_new = c.step(uB, upB, n, well)
        rate += np.angle(uB_new[didx] * np.conj(uB[didx]))
        uB, upB = uB_new, uB
        sig[k] = np.imag((uA[didx] - uB[didx]) / uB[didx])
    return sig, rate / c.T_RUN, float(np.abs(u[np.argmin(np.abs(c.x - c.XC))]))


def centroid(s):
    k = int(np.argmax(np.abs(s))); lo, hi = max(0, k - 80), min(len(s), k + 81)
    w = s[lo:hi] ** 2; t = np.arange(lo, hi)
    return float((t * w).sum() / w.sum())


def xcorr_lag(a, b, maxlag=40):
    """lag (ticks) by which a is delayed relative to b, maximising their correlation; parabolic refinement."""
    lags = np.arange(-maxlag, maxlag + 1)
    cc = np.array([np.sum(a[max(0, L):len(a) + min(0, L)] * b[max(0, -L):len(b) - max(0, L)]) for L in lags])
    k = int(np.argmax(cc)); k = min(max(k, 1), len(lags) - 2)
    y0, y1, y2 = cc[k - 1], cc[k], cc[k + 1]; den = y0 - 2 * y1 + y2
    return float(lags[k] + (0.5 * (y0 - y2) / den if den != 0 else 0.0))


def main():
    print("D4 route 5b.  Prereg: preregs/D4_route5b_prereg.md\n")
    M2 = 2 * c.X0 * c.Vpp(c.X0); cs_pred = np.sqrt(M2 / (M2 + 4 * c.W0 ** 2))
    sv, rv, _ = experiment(0.0)
    tv = np.array([centroid(sv[:, j]) for j in range(len(didx))])
    segs = [(-300, -100), (-100, 100), (100, 300)]
    pos = {d: j for j, d in enumerate(DETS)}
    vseg = [(b - a) / (tv[pos[b]] - tv[pos[a]]) for a, b in segs]
    vm = float(np.mean(vseg)); spread = float(np.std(vseg) / vm)
    c1 = spread < 0.01 and abs(vm / cs_pred - 1) < 0.02
    print(f"C1 vacuum: segment speeds " + ", ".join(f"{v:.4f}" for v in vseg) + f" (spread {100 * spread:.2f}%), predicted c_s "
          f"{cs_pred:.4f} -> {'pass' if c1 else 'FAIL'}")
    scat = float(np.std([xcorr_lag(sv[:, j], sv[:, j]) for j in range(len(didx))]))
    print(f"   delay estimator self-check (vacuum against itself): scatter {scat:.2e} ticks\n")
    for U0 in (0.5, 1.0):
        ss, rs, amp = experiment(U0)
        dt = np.array([xcorr_lag(ss[:, j], sv[:, j]) for j in range(len(didx))])
        xin = amp ** 2; M2i = 2 * xin * c.Vpp(xin); cs_in = np.sqrt(M2i / (M2i + 4 * c.W0 ** 2))
        def n_minus_1(a, b):
            return (dt[pos[b]] - dt[pos[a]]) * vm / (b - a)
        n_in = 1 + n_minus_1(-20, 20); n_n1 = 1 + n_minus_1(20, 50); n_n2 = 1 + n_minus_1(50, 100); n_far = 1 + n_minus_1(100, 300)
        total = float(dt[pos[300.0]] - dt[pos[-300.0]])
        noise = max(5 * scat, 0.02)
        kind = "SQUEEZED" if (n_in > 1 and total > noise) else "STRETCHED" if (n_in < 1 and total < -noise) else "NONE"
        ratio = (n_far - 1) / (n_in - 1) if n_in != 1 else float("nan")
        rng = "LONG-RANGE" if (kind != "NONE" and ratio >= 0.10) else "LOCAL"
        drate = rs / rv - 1
        c2 = abs(drate[0]) < 1e-5 and abs(drate[-1]) < 1e-5
        dr_in = float(np.mean(drate[(np.abs(DETS) == 20)]))
        ident = c2 and kind == "SQUEEZED" and abs(-dr_in - (n_in - 1)) <= 0.2 * abs(n_in - 1)
        print(f"U0 = {U0}: amplitude at the centre {amp:.5f} (vacuum {c.A0:.5f}); predicted n inside {cs_pred / cs_in:.4f}")
        print(f"   delays against the vacuum at the detectors: " + ", ".join(f"{d:+.0f}:{t:+.3f}" for d, t in zip(DETS, dt)))
        print(f"   index n: slab [-20,+20] {n_in:.4f}; [+20,+50] {n_n1:.5f}; [+50,+100] {n_n2:.5f}; far [+100,+300] {n_far:.6f}; "
              f"(n_far - 1)/(n_in - 1) = {ratio:+.4f}")
        print(f"   total delay across [-300, +300]: {total:+.3f} ticks")
        print(f"   C2 (far clocks settled within 1e-5): rate at -300 / +300 {drate[0]:+.2e} / {drate[-1]:+.2e} -> {'pass' if c2 else 'FAIL'}; "
              f"clock's rate near the slab {dr_in:+.2e}" + ("" if c2 else " (VOID: background not settled)"))
        print(f"   -> {kind}, {rng}; V. Luna's identity {'HOLDS' if ident else 'FAILS' if c2 else 'not testable (C2 failed)'}\n")
    print(f"CONTROL C1: {'pass' if c1 else 'FAIL -- nothing above is read'}")


if __name__ == "__main__":
    main()
