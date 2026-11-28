#!/usr/bin/env python3
"""D4, route 10 -- temporal inertia in a LOCAL arena: a 32^3 lattice of clock sites, each in step only with its six neighbours; inertia
I = mu (1 + kappa rho), rho = the density of turning among the in-step neighbours; turning conserved by antisymmetric neighbour torques.
Does the slowing near a concentration (a denser central ball) fall off with distance, and in what form?

Pre-registration: ../preregs/D4_route10_prereg.md (registered 2026-11-28, before this script).
Usage: python3 d4_inertia_local.py 2e-4 | 2e-3 | 2e-2     (the torque strength J; each part runs kappa = 0, 0.5, 2.0)
Standalone. Runtime: 10-30 minutes per part.

RUN NOTE (2026-11-28, after the runs of record; code unchanged since the smoke test, apart from the empty shell 0 fixed before the run):
  VERDICT FAIL -- no GRAVITY-LIKE PROFILE at any (J, kappa).
  Weak J = 2e-4: the lattice is OUT OF STEP (control density in step ~0.34, the random-phase value). Short-range effect, sign set by kappa:
    kappa = 0.5 near shells FASTER (+2.2e-2 at r = 4, gone by r = 9); kappa = 2 near shells SLOWER (-7.1e-3 at r = 4 to -1.7e-3 at r = 10)
    = the nearest miss: criteria 1 and 2 pass (2 by 15%), criterion 3 fails (r = 6 slower than r = 5 by 2.6 SE), sign reverses beyond
    r = 11 (+2.4e-3 at r = 13); exponential (decay length 3.3) fits better than a power law.
  Intermediate J = 2e-3: the lattice LOCKS (density 0.90); the concentration slips against it and the whole lattice SPEEDS UP uniformly
    (+1.7e-3 / +3.7e-3 at kappa = 0.5 / 2) with a contact bump at r = 4 -- the opposite of gravity's sign.
  Strong J = 2e-2: ONE RATE; the lattice slows UNIFORMLY by ~1% (-1.48e-3 at kappa = 0.5, varying 1.3% from r = 4 to 14; -6.9e-4 at
    kappa = 2) = route 9's universal slowing on a local lattice. kappa = 0: no effect above noise.
  LABELS: "slowed near, profile fails the rule" is this script's fallthrough, not in the prereg's list (UNIFORM / CONTACT ONLY / NONE); it
    is printed for the near miss and for J = 2e-2, where the registered UNIFORM test (3 SE) fails only because the SEs are ~1e-7.
    The verdict is unaffected.
  FORM: where the readout discriminates (J = 2e-4; J = 2e-3 at kappa = 0.5) the skater's 1/(1 + kappa rho) fits better than compounding;
    elsewhere neither fits (RMS 0.25-1.3) -- a weakness of this readout: it divides by the FINAL turning L1, not its time average (route 9
    averaged), and in a locked lattice the turning sloshes between sites.
  HEAT: sits where clocks slip. Out of step: even, the concentration cold. Locked: the concentration slips and is HOT, the contact shell
    5-62x the control, the excess falling with distance but still 2-3x at r = 12 although the tick does not change with r.
"""
import sys

import numpy as np

NL, RC, MU_C, SIG = 32, 3.0, 4.0, 0.005
BURN, T, WIN = 10000, 50000, 100
KAPPAS = (0.0, 0.5, 2.0)
c = (NL - 1) / 2.0
X, Y, Z = np.meshgrid(np.arange(NL), np.arange(NL), np.arange(NL), indexing="ij")
RAD = np.sqrt((X - c) ** 2 + (Y - c) ** 2 + (Z - c) ** 2)
SHELL = np.floor(RAD + 0.5).astype(int)
DIRS = [(0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)]
VALID = []
for ax, sh in DIRS:
    v = np.ones((NL, NL, NL), bool); idx = [slice(None)] * 3
    idx[ax] = slice(NL - 1, NL) if sh == 1 else slice(0, 1)          # roll(-sh) brings site i+sh; the edge has no such neighbour
    v[tuple(idx)] = False; VALID.append(v)


def nb(a, ax, sh):
    return np.roll(a, -sh, axis=ax)


def run(J, kappa, conc):
    mu = np.where(conc & (RAD <= RC), MU_C, 1.0) if conc else np.ones((NL, NL, NL))
    L = 0.2 * mu; th = np.zeros((NL, NL, NL)); rng = np.random.default_rng(5800)
    s_acc = np.zeros_like(th); w_acc = np.zeros_like(th); wq = np.zeros_like(th); ws = np.zeros_like(th); nw = 0; wc = 0
    rho_acc = np.zeros_like(th)
    for t in range(BURN + T):
        rho = np.zeros_like(th); torque = np.zeros_like(th)
        for (ax, sh), v in zip(DIRS, VALID):
            d = nb(th, ax, sh) - th
            rho += v * nb(mu, ax, sh) * np.maximum(np.cos(d), 0)
            torque += v * np.sin(d)
        rho /= 6.0
        I = mu * (1 + kappa * rho)
        L = L + J * torque
        step = L / I + SIG * rng.standard_normal(th.shape)
        th = th + step
        if t >= BURN:
            s_acc += step; rho_acc += rho; w_acc += step; wc += 1
            if wc == WIN:
                m = w_acc / WIN; ws += m; wq += m * m; nw += 1; w_acc[:] = 0; wc = 0
    s = s_acc / T; Tslow = wq / nw - (ws / nw) ** 2
    return s, rho_acc / T, Tslow, L, mu


def shells(a, rs):
    return np.array([a[SHELL == r].mean() for r in rs]), np.array([a[SHELL == r].std(ddof=1) / np.sqrt((SHELL == r).sum()) for r in rs])


def main(Jkey):
    J = float(Jkey)
    rs = np.arange(4, 15)
    print(f"D4 route 10, J = {J}: 32^3 lattice, six neighbours, concentration = central ball r <= {RC} with mu = {MU_C}.  "
          f"Prereg: preregs/D4_route10_prereg.md\n")
    for kappa in KAPPAS:
        s0, rho0, T0, _, _ = run(J, kappa, False)
        s1, rho1, T1, L1, mu1 = run(J, kappa, True)
        ds = s1 - s0
        m, se = shells(ds, rs)
        core = s1[RAD <= RC].mean()
        near = (m[0] + m[1]) / 2; near_se = np.sqrt(se[0] ** 2 + se[1] ** 2) / 2
        farv = np.abs(m[8:11]).mean()
        c1 = near < -3 * near_se
        c2 = abs(near) >= 3 * farv
        mono = all(abs(m[k + 1]) <= abs(m[k]) + se[k + 1] for k in range(0, 8))
        uniform = np.all(np.abs(m - m.mean()) < 3 * np.maximum(se, 1e-12))
        grav = kappa > 0 and c1 and c2 and mono
        cls = ("GRAVITY-LIKE PROFILE" if grav else "UNIFORM" if uniform else
               "CONTACT ONLY" if (c1 and abs(m[1]) < 3 * se[1]) else "NONE" if not c1 else "slowed near, profile fails the rule")
        print(f"kappa = {kappa}: control mean tick {s0.mean():.6f}; concentration's own tick {core:.6f}")
        print("   delta s by shell r = 4..14: " + ", ".join(f"{r}:{v:+.2e}" for r, v in zip(rs, m)))
        print(f"   standard errors: " + ", ".join(f"{v:.1e}" for v in se))
        ok = np.abs(m[:9]) > 0
        if ok.sum() >= 5 and np.all(m[:9][ok] != 0):
            y = np.log(np.abs(m[:9])); x = rs[:9]
            pl = np.polyfit(np.log(x), y, 1); ex = np.polyfit(x, y, 1)
            rpl = np.sqrt(np.mean((y - np.polyval(pl, np.log(x))) ** 2)); rex = np.sqrt(np.mean((y - np.polyval(ex, x)) ** 2))
            print(f"   shape over r = 4-12: power law slope {pl[0]:+.2f} (residual {rpl:.3f}); exponential decay length {-1 / ex[0]:.2f} "
                  f"(residual {rex:.3f}) -> {'power law' if rpl < rex else 'exponential'} fits better")
        if kappa > 0:
            rr = np.arange(1, 15); q = np.array([(s1 / (L1 / mu1))[SHELL == r].mean() for r in rr])
            rh = np.array([rho1[SHELL == r].mean() for r in rr])
            sk = 1 / (1 + kappa * rh); cp = np.exp(-kappa * rh)
            print(f"   form (shell averages): RMS residual against 1/(1 + kappa rho) {np.sqrt(np.mean((q - sk) ** 2)):.2e}, "
                  f"against exp(-kappa rho) {np.sqrt(np.mean((q - cp) ** 2)):.2e}")
        Tm1, _ = shells(T1, rs); Tm0, _ = shells(T0, rs)
        print(f"   heat T_slow by shell (with / control) at r = 4, 8, 12: {Tm1[0]:.2e}/{Tm0[0]:.2e}, {Tm1[4]:.2e}/{Tm0[4]:.2e}, "
              f"{Tm1[8]:.2e}/{Tm0[8]:.2e}; in the concentration {T1[RAD <= RC].mean():.2e}")
        print(f"   -> {cls}\n")


if __name__ == "__main__":
    main(sys.argv[1])
