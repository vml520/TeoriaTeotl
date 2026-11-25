#!/usr/bin/env python3
"""D3, route 17 -- frame clocks with VECTOR rates (angular velocity) vs a scalar-rate control.

Pre-registration: ../preregs/D3_routes17_19_prereg.md (route 17; registered 2026-11-24, before this script).
Frames R_i in SO(3) as unit quaternions; fixed attractive links -(J/N) sum O_ij, O = Tr(R_i^T R_j)/3 = (4(q_i.q_j)^2 - 1)/3.
Each tick each frame turns by exp(omega_i) in the space frame: omega_i = (0, 0, 0.2) + domega_i.
Arm V: domega_i uniform in a ball of radius 0.03.  Arm S: domega_i = (0, 0, u), u uniform over +-0.03.
Polarity-aware distance d = sqrt(2 - 2 <O>). Standalone. Runtime: a few minutes.

RUN NOTE (2026-11-24, after the run of record; code unchanged): VERDICT FAIL by the registered rule -- the population
  synchronises strongly (mean overlap 0.95-0.98) and the jitter raises an eigenvalue floor above the 5% cut (rank 199).
  POST HOC, NOT COUNTED: at J = 0.1 vector rates give THREE eigenvalues above the floor (0.253, 0.188, 0.158 vs ~0.048)
  and scalar rates ONE (0.326); J = 0.2 the same pattern; at J = 0.4 the offsets vanish into the floor. Counting it needs a
  registered, floor-aware test.
"""
import numpy as np

N, SIGMA, R = 200, 0.05, 0.03
BURN, T = 20000, 150000


def qmul(a, b):
    w1, x1, y1, z1 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    w2, x2, y2, z2 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2, w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
                     w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2, w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2], axis=-1)


def rotq(v):
    ang = np.linalg.norm(v, axis=-1, keepdims=True)
    ax = v / np.maximum(ang, 1e-15)
    return np.concatenate([np.cos(ang / 2), ax * np.sin(ang / 2)], axis=-1)


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def run(arm, J, rng):
    if arm == "V":
        u = unit(rng.standard_normal((N, 3))) * (R * rng.uniform(0, 1, N) ** (1 / 3))[:, None]
    else:
        u = np.zeros((N, 3)); u[:, 2] = rng.uniform(-R, R, N)
    omega = u + np.array([0.0, 0.0, 0.2])
    step = rotq(omega)                                   # each clock's own per-tick rotation
    q = unit(rng.standard_normal((N, 4)))
    acc = [np.zeros((N, N)), np.zeros((N, N))]; cnt = [0, 0]; order = []
    for t in range(BURN + T):
        q = unit(qmul(step, q))                          # turning (space frame)
        Qm = q @ q.T
        F = (J / N) * (((8.0 / 3.0) * Qm) @ q); F -= (F * q).sum(1)[:, None] * q
        xi = SIGMA * rng.standard_normal((N, 4)); xi -= (xi * q).sum(1)[:, None] * q
        q = unit(q + F + xi)
        if t >= BURN and (t - BURN) % 4 == 0:
            O = (4 * (q @ q.T) ** 2 - 1) / 3
            h = 0 if t < BURN + T // 2 else 1
            acc[h] += O; cnt[h] += 1
            order.append(O.mean())
    return acc[0] / cnt[0], acc[1] / cnt[1], float(np.mean(order))


def geometry(O1, O2):
    O = 0.5 * (O1 + O2)
    off = ~np.eye(N, dtype=bool)
    d = np.sqrt(np.clip(2 - 2 * O, 0, None)); np.fill_diagonal(d, 0.0)
    Jc = np.eye(N) - np.ones((N, N)) / N
    ev = np.sort(np.linalg.eigvalsh(-0.5 * Jc @ (d ** 2) @ Jc))[::-1]
    rank = int(np.sum(ev > 0.05 * ev[0]))
    rs = np.sort(d[off]); lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
    grid = np.linspace(lo, hi, 25)
    slope = np.polyfit(np.log(grid), np.log(np.maximum([np.sum(rs < r) for r in grid], 1)), 1)[0] if (hi - lo > 1e-6 and lo > 0) else float("nan")
    return rank, slope, float(np.max(np.abs(O1 - O2)[off])), ev[:6], lo, hi


def main():
    print("D3 route 17 -- frame clocks with vector rates.  Prereg: preregs/D3_routes17_19_prereg.md\n")
    out = {}
    for arm, title in (("V", "ARM V  vector rates (angular velocities in a ball of radius 0.03)"),
                       ("S", "ARM S  scalar control (all turn about one axis, rates over +-0.03)")):
        print("=" * 100); print(title); print("=" * 100)
        for i, J in enumerate([0.1, 0.2, 0.4]):
            O1, O2, order = run(arm, J, np.random.default_rng(1700 + 10 * (arm == "S") + i))
            rank, slope, pers, ev, lo, hi = geometry(O1, O2)
            out[(arm, J)] = (rank, slope, pers, order)
            print(f"  J = {J}: G1 mean overlap {order:.3f};  G2 rank {rank} (top six " + ", ".join(f"{e:.3g}" for e in ev) +
                  f"); correlation dimension [{lo:.3f}, {hi:.3f}]: {slope:.2f}; persistence {pers:.3f}")
        print()
    print("=" * 100)
    tied = any(out[("V", J)][0] == 3 and 2.7 <= out[("V", J)][1] <= 3.3 and out[("V", J)][2] < 0.1 and out[("V", J)][3] > 0.5
               and abs(out[("S", J)][1] - 1) < 0.5 for J in (0.1, 0.2, 0.4))
    print(f"VERDICT route 17: {'SPACE (TIED to SO(3) generators)' if tied else 'FAIL'}")
    for J in (0.1, 0.2, 0.4):
        v, s = out[("V", J)], out[("S", J)]
        print(f"  J = {J}: vector (rank {v[0]}, cd {v[1]:.2f}, pers {v[2]:.3f}, overlap {v[3]:.2f})  |  scalar (rank {s[0]}, cd {s[1]:.2f}, "
              f"pers {s[2]:.3f}, overlap {s[3]:.2f})")


if __name__ == "__main__":
    main()
