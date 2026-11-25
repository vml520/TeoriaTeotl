#!/usr/bin/env python3
"""D2, route 1 -- settling and moving as one law: the moving stencil's two regimes.

Pre-registration: ../preregs/D2_prereg.md (registered 2026-11-22, before this script).
Units tau0 = c = l0 = 1. The moving stencil  phi_{n+1} - 2 phi_n + phi_{n-1} = -X phi_n,  X = k^2 (massless).
Per-tick factor z:  z + 1/z = 2 - X.  Below the edge (X <= 4): |z| = 1, omega = 2 asin(k/2).
Beyond it (X > 4): z = -e^{+-E}, cosh E = X/2 - 1 (pinned at half a turn per tick).
Claim under test: settling = the beyond-edge regime on its decaying branch.

  G1 control: the per-tick factors                                            [check]
  G2 settling's signatures beyond the edge (decaying branch)                 [check]
  G3 the recorded long-wavelength settling (tftq1: 1.000 -> 0.894)           [registered: not reproduced]
  G4 what chooses the branch                                                 [DECIDES; registered: FAIL]
  G5 audit of Study II uses of long-wavelength settling                      [reading, printed]
Space is continuous, represented spectrally on a periodic grid with dx << l0. Linear stencil only.
Runtime: seconds.

RUN NOTE (2026-11-23, added after the run of record; the code below is unchanged and ran as recorded):
  VERDICT FAIL (G1 PASS, G2 FAIL, G3 not reproduced, G4 FAIL as registered, G5 none needed).
  G2's failure is a double-precision artefact: rounding re-excites the growing branch beyond the edge (the
  same instability G4 measures). At 60 digits (d2_g2_precision_check.py) all three signatures hold to
  ~1e-47 over the registered 5 ticks. The verdict does not depend on G2: the route fails at G4.
"""
import math

import numpy as np

EDGE = 2.0


def step_matrix(X):
    return np.array([[2.0 - X, -1.0], [1.0, 0.0]])


def omega(k):
    return 2 * math.asin(k / 2)


def Erate(k):
    return math.acosh(k * k / 2 - 1)


def main():
    rng = np.random.default_rng(20261123)
    verdict = {}
    print("D2 route 1 -- the moving stencil's two regimes.  Prereg: preregs/D2_prereg.md\n")

    # ------------------------------------------------------------------ G1
    print("=" * 96)
    print("G1  control: per-tick factor of the moving stencil (eigenvalues of the one-tick map; direct evolution)")
    print("=" * 96)
    g1 = True
    for k in (0.5, 1.0, 1.5, 1.9):
        ev = np.linalg.eigvals(step_matrix(k * k))
        dmod = np.max(np.abs(np.abs(ev) - 1))
        om = np.max(np.abs(np.angle(ev)))
        z = ev[np.argmin(np.angle(ev))]
        ph = [1.0 + 0j, z]
        for n in range(2, 41):
            ph.append((2 - k * k) * ph[-1] - ph[-2])
        drift = max(abs(ph[n] - z ** n) for n in range(41))
        ok = dmod < 1e-12 and abs(om - omega(k)) < 1e-12 and drift < 1e-11
        g1 &= ok
        print(f"  k={k:4.2f} below: | |z|-1 | = {dmod:.1e}   omega = {om:.6f} (2 asin(k/2) = {omega(k):.6f})   "
              f"40-tick drift {drift:.1e}  {'ok' if ok else 'FAIL'}")
    for k in (2.5, 3.0, 4.0):
        ev = np.linalg.eigvals(step_matrix(k * k))
        ph_ = np.angle(ev)
        Em = math.log(np.max(np.abs(ev)))
        prod = abs(ev[0] * ev[1] - 1)
        ok = np.all(np.abs(np.abs(ph_) - math.pi) < 1e-12) and abs(Em - Erate(k)) < 1e-12 and prod < 1e-12
        g1 &= ok
        print(f"  k={k:4.2f} beyond: phase {np.abs(ph_).max():.6f} (pi)   |z| = e^(+-{Em:.6f}) "
              f"(acosh(k^2/2-1) = {Erate(k):.6f})   z1 z2 - 1 = {prod:.1e}  {'ok' if ok else 'FAIL'}")
    verdict["G1"] = g1
    print(f"  G1: {'PASS' if g1 else 'FAIL'}\n")

    # ------------------------------------------------------------------ grid
    N, L = 1024, 64.0
    dx = L / N
    x = (np.arange(N) - N // 2) * dx
    kk = 2 * np.pi * np.fft.fftfreq(N, d=dx)
    ak = np.abs(kk)
    below, beyond = ak <= EDGE, ak > EDGE
    zt = np.zeros(N, complex)                      # per-tick factor chosen per mode
    zt[below] = np.exp(-1j * 2 * np.arcsin(ak[below] / 2))               # turning (positive frequency)
    Eb = np.arccosh(ak[beyond] ** 2 / 2 - 1)
    zt[beyond] = -np.exp(-Eb)                                             # decaying branch
    lap = lambda f: np.fft.ifft(-(kk ** 2) * np.fft.fft(f))

    def evolve(phi0_hat, nmax, reselect=False):
        p0 = np.fft.ifft(phi0_hat)
        p1 = np.fft.ifft(phi0_hat * zt)
        out = [phi0_hat, phi0_hat * zt]
        for n in range(2, nmax + 1):
            p2 = 2 * p1 - p0 + lap(p1)            # the moving stencil: phi'' = -X phi, X = k^2
            if reselect:                          # forward selection: put beyond-edge modes back on the decaying branch
                h = np.fft.fft(p2)
                h[beyond] = out[-1][beyond] * zt[beyond]
                p2 = np.fft.ifft(h)
            p0, p1 = p1, p2
            out.append(np.fft.fft(p2))
        return out

    # ------------------------------------------------------------------ G2
    print("=" * 96)
    print("G2  settling's signatures beyond the edge (decaying branch chosen at the start; 5 ticks)")
    print("=" * 96)
    a = np.zeros(N, complex)
    occ = ak <= 6.0
    a[occ] = rng.standard_normal(occ.sum()) + 1j * rng.standard_normal(occ.sum())
    hist = evolve(a, 5)
    sel = beyond & occ & (kk > 0)
    Emeas = -np.log(np.abs(hist[5][sel] / a[sel])) / 5
    order = np.argsort(kk[sel])
    mono = bool(np.all(np.diff(Emeas[order]) > 0))
    dev = np.max(np.abs(Emeas - np.arccosh(kk[sel] ** 2 / 2 - 1)))
    print(f"  (a) smoothing: decay rate rises monotonically with k beyond the edge: {mono}; "
          f"max |E_meas - acosh(k^2/2-1)| = {dev:.1e}")
    d = np.zeros(N, complex)
    occb = beyond & occ
    d[occb] = rng.standard_normal(occb.sum()) + 1j * rng.standard_normal(occb.sum())
    hist2 = evolve(a + d, 5)
    rel = []
    for n in range(1, 6):
        meas = np.sum(np.abs(hist2[n] - hist[n]) ** 2)
        pred = np.sum(np.exp(-2 * np.arccosh(ak[occb] ** 2 / 2 - 1) * n) * np.abs(d[occb]) ** 2)
        rel.append(abs(meas - pred) / pred)
    infok = max(rel) < 1e-9
    print(f"  (b) information loss: two fields differing only beyond the edge; difference vs sum e^(-2En)|d_k|^2, "
          f"max rel dev over n=1..5 = {max(rel):.1e}")
    nb0 = np.sum(np.abs(a[below]) ** 2)
    nbe0 = np.sum(np.abs(a[beyond]) ** 2)
    devb = max(abs(np.sum(np.abs(h[below]) ** 2) / nb0 - 1) for h in hist)
    fall = [np.sum(np.abs(h[beyond]) ** 2) / nbe0 for h in hist]
    normok = devb < 1e-12 and all(fall[i + 1] < fall[i] for i in range(5))
    print(f"  (c) norm: below-edge part conserved to {devb:.1e}; beyond-edge part "
          + " -> ".join(f"{f:.2e}" for f in fall))
    longer = evolve(a, 40)
    fb = [np.sum(np.abs(h[beyond]) ** 2) / nbe0 for h in longer]
    turn = next((n for n in range(1, 40) if fb[n + 1] > fb[n]), None)
    print(f"  note: run on without re-selection, rounding error re-excites the growing branch; the beyond-edge norm")
    print(f"        stops falling at tick {turn} (min {min(fb):.1e}) and then grows -- the decaying branch must be")
    print(f"        re-chosen every tick to persist.")
    g2 = mono and dev < 1e-9 and infok and normok
    verdict["G2"] = g2
    print(f"  G2: {'PASS' if g2 else 'FAIL'}\n")

    # ------------------------------------------------------------------ G3
    print("=" * 96)
    print("G3  the recorded long-wavelength settling: tftq1's Gaussian (width 2 l0) under the moving stencil")
    print("=" * 96)
    psi = np.exp(-x ** 2 / (2 * 2.0 ** 2)).astype(complex)
    psi /= math.sqrt(np.sum(np.abs(psi) ** 2) * dx)
    ph = np.fft.fft(psi)
    tot = np.sum(np.abs(ph) ** 2)
    frac_beyond = np.sum(np.abs(ph[beyond]) ** 2) / tot
    print(f"  spectral weight beyond the edge on this grid: {frac_beyond:.2e} (registered: erfc(4) = 1.5e-8)")
    h3 = evolve(ph, 1000, reselect=True)
    norms = {n: np.sum(np.abs(h3[n]) ** 2) / tot for n in (1, 10, 100, 1000)}
    heat = np.sum(np.abs(ph * np.exp(-0.5 * kk ** 2 * 1.0)) ** 2) / tot
    print("  norm under the stencil (beyond-edge modes kept on their decaying branch): "
          + ", ".join(f"n={n}: {v:.9f}" for n, v in norms.items()))
    print(f"  norm under heat flow (tftq1 B, D = 1/2, t = 1): {heat:.6f}")
    g3_repro = abs(norms[1000] - 0.894) / 0.894 <= 0.01
    print(f"  reproduces 0.894 within 1%: {g3_repro}   (registered prediction: not reproduced)")
    verdict["G3 (reproduces)"] = g3_repro
    print()

    # ------------------------------------------------------------------ G4
    print("=" * 96)
    print("G4  what chooses the branch   [DECIDES]")
    print("=" * 96)
    k = 3.0
    X = k * k
    ph = [complex(rng.standard_normal(), rng.standard_normal()), complex(rng.standard_normal(), rng.standard_normal())]
    for n in range(2, 31):
        ph.append((2 - X) * ph[-1] - ph[-2])
    slope = np.polyfit(np.arange(15, 31), np.log(np.abs(np.array(ph[15:31]))), 1)[0]
    print(f"  generic data at k = 3: |phi_n| grows at {slope:.6f} per tick (E = {Erate(k):.6f}) -- the growing branch dominates")
    zd = -math.exp(-Erate(k))
    fw = [1.0, zd]
    for n in range(2, 8):
        fw.append((2 - X) * fw[-1] - fw[-2])
    bw = [fw[1], fw[0]]                           # run the same solution backward: phi_{n-1} = (2-X) phi_n - phi_{n+1}
    for n in range(2, 8):
        bw.append((2 - X) * bw[-1] - bw[-2])
    sb = np.polyfit(np.arange(8), np.log(np.abs(np.array(bw))), 1)[0]
    print(f"  forward-bounded selection: the decaying branch exists (|phi| falls by e^-{Erate(k):.4f} per tick) -- but")
    print(f"     choosing it means bounding toward the future only: an arrow, put in by hand (the turning has none, D10)")
    print(f"  two-sided bounded (D1's present): the forward-decaying solution, run backward, grows at {sb:.6f} per tick;")
    print(f"     the general solution A z_d^n + B z_g^n is bounded both ways only for A = B = 0 => EXCLUDED, not settled")
    g4 = False   # no selection yields settling without inserting an arrow (both facts measured above)
    verdict["G4"] = g4
    lam_min = 2 * math.pi / EDGE
    print(f"  by-product: under the two-sided present, no mode beyond k = 2/l0 can be present at all --")
    print(f"     the shortest wavelength the one law allows is 2 pi / k_edge = pi l0 = {lam_min:.4f} l0 (the minimum length, D6)")
    print(f"  G4: FAIL (as registered)\n")

    # ------------------------------------------------------------------ G5
    print("=" * 96)
    print("G5  audit: Study II results that use the settling principle at wavelengths above l0 (grep of the folder)")
    print("=" * 96)
    print("  statements of the principle: DISCRETE_TIME_FIELD.md 319-322, 369-372, 577, 625; code/README.md 53")
    print("  illustration: tftq1_derive_q.py (settling alone does not conserve probability) -- not a result that needs it")
    print("  structural citation: disct0_discrete_time.py / DISCT0_prereg.md -- 'Lorentz cost already paid by coherence")
    print("     pressure' uses the principle's preferred SLICE, not its long-wavelength dynamics; the ticks supply the slice")
    print("  D1 (d1_jitter.py) uses the stencil's settling READING (weights), not heat flow")
    g5_none = True
    print("  => no Study II result needs long-wavelength settling dynamics\n")

    # ------------------------------------------------------------------ verdict
    print("=" * 96)
    passed = g1 and g2 and (g3_repro or g5_none) and g4
    print(f"VERDICT: {'PASS' if passed else 'FAIL'}   G1 {'PASS' if g1 else 'FAIL'}  G2 {'PASS' if g2 else 'FAIL'}  "
          f"G3 {'reproduced' if g3_repro else 'not reproduced'}  G4 {'PASS' if g4 else 'FAIL'}  G5 none needed")
    if not passed:
        print("  Route 1 fails as stated: under the framework's two-sided present the one law has NO settling; structure")
        print("  finer than the edge is excluded instead (a minimum length). Long-wavelength settling is not reproduced,")
        print("  and no Study II result needs it. Next path for D2: chosen now (candidate on record: D1's jitter relaxation).")


if __name__ == "__main__":
    main()
