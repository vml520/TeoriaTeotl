#!/usr/bin/env python3
"""D3, route 4 -- resonance from the field's nonlinear potential (clocks with an amplitude in the Mexican hat).

Pre-registration: ../preregs/D3_routes456_prereg.md (route 4; registered 2026-11-23, before this script).
psi_i = rho_i e^{i a_i}. Each tick: turn psi_i *= e^{i w_i}; settle psi_i += -lam(|psi_i|^2 - 1) psi_i + (K/N) sum_j (psi_j - psi_i);
jitter by sigma on real and imaginary parts. Resonance H_ij(p,q) = |<e^{i(q a_i - p a_j)}>|; d = -ln max H.
Standalone. Runtime: a few minutes.

RUN NOTE (2026-11-23, after the run of record; code unchanged): VERDICT FAIL. No p:q locking at any setting.
  WHY: with a soft amplitude the coupling overpowers the potential and the clocks stop turning (amplitude
  death: mean amplitude 0.096 and 0.196); with a stiff amplitude they behave as phases (7130 of 7140 pairs 1:1).
  The window lam/K ~ 1 between death and stiffness is untested.
"""
import itertools
import math

import numpy as np

SEED = 20261125
N, NTWIN = 120, 20
SETTINGS = [(0.05, 0.3, 0.05), (0.5, 0.3, 0.05), (0.05, 0.1, 0.05)]
BURN, T, EVERY, NB = 20000, 400000, 4, 20
PQ = [(1, 1), (1, 2), (1, 3), (2, 3), (1, 4), (3, 4)]


def run(omega, lam, K, sigma, rng, stiff=False):
    n = len(omega)
    psi = np.exp(1j * rng.uniform(0, 2 * np.pi, n))
    acc = np.zeros((len(PQ), NB, n, n), complex)
    per = T // NB
    rho_s = 0.0
    cnt = 0
    for t in range(BURN + T):
        psi = psi * np.exp(1j * omega)
        mean = psi.mean()
        psi = psi + (0 if stiff else -lam * (np.abs(psi) ** 2 - 1) * psi) + K * (mean - psi) * (n / max(n, 1)) \
            + sigma * (rng.standard_normal(n) + 1j * rng.standard_normal(n))
        if stiff:
            psi = psi / np.abs(psi)
        if t >= BURN and (t - BURN) % EVERY == 0:
            b = min((t - BURN) // per, NB - 1)
            u = psi / np.abs(psi)
            for idx, (p, q) in enumerate(PQ):
                acc[idx, b] += np.outer(u ** q, np.conj(u) ** p)
            rho_s += np.abs(psi).mean()
            cnt += 1
    acc /= (per / EVERY)
    return np.abs(acc.mean(axis=1)), np.abs(acc).std(axis=1, ddof=1) / math.sqrt(NB), rho_s / cnt


def control_kernel(dw, K, sigma, M=2000):
    """Two unit clocks: phase-difference chain for this script's exact update (turn, settle, jitter, normalise)."""
    phi = np.linspace(-np.pi, np.pi, M, endpoint=False)
    ps = phi + dw
    d1 = np.angle(1 - K / 2 + (K / 2) * np.exp(-1j * ps))
    d2 = np.angle(1 - K / 2 + (K / 2) * np.exp(1j * ps))
    mu = ps + d1 - d2
    P = np.zeros((M, M))
    for wrap in range(-3, 4):
        diff = phi[None, :] - mu[:, None] + 2 * np.pi * wrap
        P += np.exp(-diff ** 2 / (4 * sigma ** 2))
    P /= P.sum(axis=1, keepdims=True)
    p = np.ones(M) / M
    for _ in range(20000):
        p2 = p @ P
        if np.max(np.abs(p2 - p)) < 1e-15:
            break
        p = p2
    return abs(np.sum(p * np.exp(1j * phi)))


def geometry(H, S, twins):
    n = H.shape[0]
    np.fill_diagonal(H, 1.0)
    d = -np.log(np.clip(H, 1e-300, None))
    sd = S / np.clip(H, 1e-300, None)
    np.fill_diagonal(sd, 0.0)
    off = d[~np.eye(n, dtype=bool)]
    nviol, worst = 0, -1e9
    for i, j, k in itertools.combinations(range(n), 3):
        for a, b, c in ((i, j, k), (j, k, i), (k, i, j)):
            s = math.sqrt(sd[a, c] ** 2 + sd[a, b] ** 2 + sd[b, c] ** 2)
            zv = (d[a, c] - d[a, b] - d[b, c]) / s if s > 0 else 0.0
            worst = max(worst, zv)
            nviol += zv > 5
    Jc = np.eye(n) - np.ones((n, n)) / n
    ev = np.sort(np.linalg.eigvalsh(-0.5 * Jc @ (d ** 2) @ Jc))[::-1]
    nsig = int(np.sum(ev > 0.05 * ev[0]))
    rs = np.sort(off)
    lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
    grid = np.linspace(lo, hi, 25)
    slope = np.polyfit(np.log(grid), np.log([np.sum(rs < r) for r in grid]), 1)[0]
    return dict(off=off, nviol=nviol, worst=worst, nsig=nsig, ev=ev, slope=slope, lo=lo, hi=hi)


def twin_test(H11, S11, twins):
    n = H11.shape[0]
    d = -np.log(np.clip(H11, 1e-300, None)); sd = S11 / np.clip(H11, 1e-300, None)
    w, c = 0.0, 0
    for a, b in twins:
        for k in range(n):
            if k in (a, b):
                continue
            zz = abs(d[a, k] - d[b, k]) / math.hypot(sd[a, k], sd[b, k])
            w = max(w, zz); c += zz > 5
    return c, w


def main():
    rng = np.random.default_rng(SEED)
    print("D3 route 4 -- resonance from the field's nonlinear potential.  Prereg: preregs/D3_routes456_prereg.md\n")
    print("=" * 100)
    print("G1  control: amplitude held at 1 (lam -> infinity), two clocks vs this update's phase-difference chain")
    print("=" * 100)
    K, sigma, dw = 0.1, 0.05, 0.05
    ref = control_kernel(dw, K, sigma)
    Hm, Hs, _ = run(np.array([0.7 + dw / 2, 0.7 - dw / 2]), 0.0, K, sigma, rng, stiff=True)
    pull = (Hm[0, 0, 1] - ref) / Hs[0, 0, 1]
    g1 = abs(pull) <= 3
    print(f"  simulated {Hm[0, 0, 1]:.5f} +- {Hs[0, 0, 1]:.5f}   chain {ref:.5f}   pull {pull:+.2f}   "
          f"(route 3's phase-model value 0.98465)   {'PASS' if g1 else 'FAIL'}\n")
    base = rng.uniform(0.2, 1.2, N - NTWIN)
    omega = np.concatenate([base, base[:NTWIN]])
    twins = [(a, N - NTWIN + a) for a in range(NTWIN)]
    allpq = PQ + [(q, p) for p, q in PQ if p != q]
    out = []
    for lam, K, sigma in SETTINGS:
        print("=" * 100)
        print(f"Setting lam = {lam}, K = {K}, sigma = {sigma}   (amplitude {'soft' if lam < 0.1 else 'stiff'})")
        print("=" * 100)
        Hm, Hs, rho = run(omega, lam, K, sigma, rng)
        Hall = np.concatenate([Hm, np.transpose(Hm[1:], (0, 2, 1))]); Sall = np.concatenate([Hs, np.transpose(Hs[1:], (0, 2, 1))])
        best = np.argmax(Hall, axis=0)
        Hb = np.take_along_axis(Hall, best[None], 0)[0]; Sb = np.take_along_axis(Sall, best[None], 0)[0]
        nres, ratios, close, n11 = 0, {}, [], 0
        for i, j in itertools.combinations(range(N), 2):
            pq = allpq[best[i, j]]
            if Hb[i, j] > 10 * Sb[i, j]:
                if pq == (1, 1):
                    n11 += 1
                else:
                    nres += 1; ratios[pq] = ratios.get(pq, 0) + 1
                    close.append(abs(omega[i] / omega[j] - pq[0] / pq[1]))
        print(f"  mean amplitude {rho:.3f}")
        print(f"  G2 resonance: pairs locked at p:q != 1:1 above 10 sigma: {nres}  (1:1: {n11}) of {N * (N - 1) // 2}")
        if ratios:
            print("     by ratio: " + ", ".join(f"{p}:{q} x{c}" for (p, q), c in sorted(ratios.items(), key=lambda x: -x[1]))
                  + f";  median |w_i/w_j - p/q| = {np.median(close):.4f}")
        G = geometry(Hb.copy(), Sb, twins)
        tc, tw = twin_test(Hm[0].copy(), Hs[0], twins)
        print(f"  distances: min {G['off'].min():.3f} median {np.median(G['off']):.3f} max {G['off'].max():.3f}")
        print(f"  G3 triangle beyond 5 sigma: {G['nviol']} (worst {G['worst']:+.1f})   G4 twins ((1,1) coherence) beyond 5 sigma: {tc} (worst {tw:.1f})")
        print(f"  G5 MDS above 5%: {G['nsig']} (top five " + ", ".join(f"{e:.3g}" for e in G['ev'][:5]) +
              f");  correlation dimension on [{G['lo']:.2f}, {G['hi']:.2f}]: {G['slope']:.2f}\n")
        out.append(dict(nres=nres, three=(G['nsig'] == 3 and 2.7 <= G['slope'] <= 3.3)))
    print("=" * 100)
    present = any(o["nres"] > 0 for o in out)
    three = all(o["three"] for o in out)
    print(f"VERDICT: {'PASS' if (present and three) else 'FAIL'}   G1 {g1}   resonance present: {present}   three at all settings: {three}")


if __name__ == "__main__":
    main()
