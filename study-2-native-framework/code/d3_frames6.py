#!/usr/bin/env python3
"""D3, route 35 -- the frame variant (A3A) with its OWN coupling: the field's overlap on A3A's vacuum,
O_A = Re Tr(Psi_i^+ Psi_j) / Tr(Psi^+ Psi) = (Tr(R_i^T R_j) - n_i.n_j) / 2, used in both the coupling and the distance.

Pre-registration: ../preregs/D3_route35_prereg.md (registered 2026-11-25, before this script; run after routes 33-34).
Usage: python3 d3_frames6.py 35a | 35b | 35c     (each part runs the G0 harness check first and stops if it fails)
Measures: route 25's rate-driven dimension and the fourth embedding eigenvalue, from d3_frames4.py (imported, unchanged).
Runtime: 15-40 minutes per part.

RUN NOTE (2026-11-25, after the runs of record; code unchanged since the pre-run harness and smoke test):
  G0 harness PASSES in every part (overlap 7.8e-16; force vs finite differences 2.7e-10).
  35a SURVIVES: 6 of 6 runs lock, every one a clean 3 (e_4 = 1.01-1.16 x floor), still and moving, sigma 0.02 and 0.05.
  35b SURVIVES: 4 of 4 clean 3 (e_4 = 1.01-1.13 x floor).
  35c SKELETON CHANGES: all 12 histories end in TWO antipodal corners (mutual overlap -0.98, sizes 46-74), rank 1. No square, no
    octahedron. Under the field's own overlap the grown polarity is the half-spin -- the clock half a cycle apart.
  OVERALL: the frame variant's three SURVIVES its own coupling; the Klein tetrahedron (route 18) belonged to the symmetric overlap.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d3_frames4 as d4  # noqa: E402

BURN, T = 20000, 100000
SIG_PAULI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]


# ------------------------------------------------------------------------------------------------ the field's own overlap
def overlapA(q):
    nz = d4.body_z(q)
    return (4 * (q @ q.T) ** 2 - 1 - nz @ nz.T) / 2


def gradA(q, W):
    """d/dq_i of sum_j W_ij O_A(q_i, q_j): 4 sum_j W_ij (q_i.q_j) q_j - (1/2) grad_{q_i} (n(q_i) . M_i), M_i = sum_j W_ij n_j."""
    G1 = 4 * ((W * (q @ q.T)) @ q)
    M = W @ d4.body_z(q)
    w, x, y, z = q.T; m1, m2, m3 = M.T
    gn = np.stack([2 * m1 * y - 2 * m2 * x, 2 * m1 * z - 2 * m2 * w - 4 * m3 * x,
                   2 * m1 * w + 2 * m2 * z - 4 * m3 * y, 2 * m1 * x + 2 * m2 * y], axis=1)
    return G1 - 0.5 * gn


def couple_A(q, W, J, sigma, rng):
    n = len(q)
    F = (J / n) * gradA(q, W); F -= (F * q).sum(1)[:, None] * q
    xi = sigma * rng.standard_normal((n, 4)); xi -= (xi * q).sum(1)[:, None] * q
    return d4.unit(q + F + xi)


def rotmat(q):
    w, x, y, z = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)],
                     [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)],
                     [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)]])


def harness():
    rng = np.random.default_rng(4999)
    q = d4.unit(rng.standard_normal((200, 4)))
    OA = overlapA(q)
    worst = 0.0
    for i in range(0, 200, 2):
        Pi = sum((rotmat(q[i])[:, 0] + 1j * rotmat(q[i])[:, 1])[a] * SIG_PAULI[a] for a in range(3))
        Pj = sum((rotmat(q[i + 1])[:, 0] + 1j * rotmat(q[i + 1])[:, 1])[a] * SIG_PAULI[a] for a in range(3))
        f = np.real(np.trace(Pi.conj().T @ Pj)) / np.real(np.trace(Pi.conj().T @ Pi))
        worst = max(worst, abs(f - OA[i, i + 1]))
    qq = d4.unit(rng.standard_normal((12, 4))); W = rng.uniform(-1, 1, (12, 12)); W = (W + W.T) / 2
    np.fill_diagonal(W, 0.0)  # no self-coupling, so the numeric derivative of the sum matches the analytic force term by term
    G = gradA(qq, W); h = 1e-6; rel = 0.0
    for i in (0, 5, 11):
        def f(v):
            q2 = qq.copy(); q2[i] = v; nz = d4.body_z(q2)
            return float(np.sum(W[i] * (4 * (q2 @ q2[i]) ** 2 - 1 - nz @ nz[i]) / 2))
        num = np.array([(f(qq[i] + h * e) - f(qq[i] - h * e)) / (2 * h) for e in np.eye(4)])
        rel = max(rel, float(np.linalg.norm(G[i] - num) / np.linalg.norm(num)))
    ok = worst < 1e-12 and rel < 1e-6
    print(f"G0 harness: overlap vs Re Tr(Psi_i^+ Psi_j)/Tr(Psi^+ Psi): max error {worst:.2e}; force vs finite differences: "
          f"max relative error {rel:.2e} -> {'PASSES' if ok else 'FAILS -- nothing below is read'}\n")
    return ok


# ------------------------------------------------------------------------------------------------ runners (coupling by O_A)
def run_topA(dL, Lc, J, sigma, rng):
    n = len(dL); L = dL + Lc; W = np.ones((n, n))
    q = d4.unit(rng.standard_normal((n, 4))); acc = np.zeros((n, n)); c = 0; ax = d4.Axis()
    for t in range(BURN + T):
        nz = d4.body_z(q)
        q = d4.unit(d4.qmul(d4.rotq(L - 0.5 * (L * nz).sum(1)[:, None] * nz), q))
        q = couple_A(q, W, J, sigma, rng)
        if t >= BURN and (t - BURN) % 4 == 0:
            acc += overlapA(q); c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            ax.add(d4.body_z(q))
    return acc / c, ax.wander()


def run_vecA(du, common, J, sigma, rng):
    n = len(du); step = d4.rotq(du + common); W = np.ones((n, n))
    q = d4.unit(rng.standard_normal((n, 4))); acc = np.zeros((n, n)); c = 0; ax = d4.Axis()
    for t in range(BURN + T):
        q = d4.unit(d4.qmul(step, q))
        q = couple_A(q, W, J, sigma, rng)
        if t >= BURN and (t - BURN) % 4 == 0:
            acc += overlapA(q); c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            ax.add(d4.body_z(q))
    return acc / c, ax.wander()


def run_skelA(rng, N=120, J=0.3, eps=0.05, sigma=0.05, burn=10000, T80=80000):
    q = d4.unit(rng.standard_normal((N, 4))); w = np.zeros((N, N)); acc = np.zeros((N, N)); c = 0
    for t in range(burn + T80):
        q = couple_A(q, w, J, sigma, rng)
        O = overlapA(q)
        w += eps * (O - w)
        if t >= burn + T80 - 20000:
            acc += O; c += 1
    return acc / c


def clean3(tag, Of, O, rates, wander):
    floor = d4.embed(Of)[0][0]; pre = d4.one_cloud(Of)
    k, frac = d4.measure_k(O, floor, rates); eh, rho, rel = d4.rho_of(O, floor, rates, 3)
    locks = pre and frac >= 0.8; good = locks and k == 3 and rel <= 2
    print(f"   {tag}: floor {floor:.4f} (one cloud {'yes' if pre else 'NO'}); mean overlap {np.mean(O):.3f}; explained {frac:.3f}; "
          f"wander {wander:.3f}; k = {k}; rate-driven eigenvalues " + ", ".join(f"{x:.3g}" for x in eh)
          + f"; e_4 = {rel:.2f} x floor -> " + ("DOES NOT LOCK" if not locks else "3, clean" if good else "NOT a clean 3"))
    return locks, good


def part_a():
    N = 120; J = 0.1; z3 = np.zeros((N, 3)); res = []
    print("35a  the native rigid body under A3A's own coupling\n")
    for seed, sig in ((4901, 0.02), (4902, 0.02), (4903, 0.05)):
        dL = d4.ball(N, 3, 0.05, np.random.default_rng(seed + 50))
        for arm, (d_, Lc) in (("still", (d4.demean(dL), np.zeros(3))), ("moving", (dL, np.array([0.0, 0.0, 0.2])))):
            Of, _ = run_topA(z3, Lc, J, sig, np.random.default_rng(seed))
            O, wnd = run_topA(d_, Lc, J, sig, np.random.default_rng(seed))
            res.append(clean3(f"seed {seed}, sigma {sig}, {arm}", Of, O, d_, wnd))
    locked = [g for lk, g in res if lk]
    v = "UNRESOLVED (no run locks)" if not locked else "SURVIVES" if all(locked) else "FAILS"
    print(f"\nRESULT 35a: {len(locked)} of {len(res)} runs lock; {sum(locked)} give a clean 3 -> {v}")


def part_b():
    N = 120; z3 = np.zeros((N, 3)); allok = True
    print("35b  frames with vector rates (route 25c's control) under A3A's own coupling\n")
    for i, (J, R, sig) in enumerate(((0.1, 0.05, 0.02), (0.1, 0.05, 0.05))):
        sd = 4920 + i
        Of, _ = run_vecA(z3, np.zeros(3), J, sig, np.random.default_rng(sd))
        du = d4.ball(N, 3, R, np.random.default_rng(sd + 100))
        for arm, (dd, com) in (("still", (d4.demean(du), np.zeros(3))), ("moving", (du, np.array([0.0, 0.0, 0.2])))):
            O, wnd = run_vecA(dd, com, J, sig, np.random.default_rng(sd))
            lk, g = clean3(f"J {J}, R {R}, sigma {sig}, {arm}", Of, O, dd, wnd); allok &= g
    print(f"\nRESULT 35b: {'SURVIVES' if allok else 'FAILS'}")


def part_c():
    print("35c  the skeleton (route 18) under A3A's own coupling: 12 random starts, grown links from 0\n")
    tally = {}; n34 = 0
    for s in range(12):
        O = run_skelA(np.random.default_rng(4950 + s))
        gs = [g for g in d4.groups(O) if len(g) >= 10]
        n = O.shape[0]; d2 = np.clip(2 - 2 * O, 0, None); np.fill_diagonal(d2, 0.0)
        Jc = np.eye(n) - np.ones((n, n)) / n
        ev = np.sort(np.linalg.eigvalsh(-0.5 * Jc @ d2 @ Jc))[::-1]
        rank = int(np.sum(ev > 0.05 * ev[0]))
        tally[rank] = tally.get(rank, 0) + 1
        n34 += int(rank >= 3 and len(gs) >= 4)
        cm = np.array([[O[np.ix_(a, b)].mean() for b in gs] for a in gs]) if gs else np.zeros((0, 0))
        print(f"   seed {s:2d}: corners {len(gs)} (sizes {[len(g) for g in gs]}); rank {rank}")
        if len(gs) >= 2:
            print("      corner overlaps: " + " | ".join(" ".join(f"{x:+.2f}" for x in row) for row in cm))
    best = max(tally)
    print(f"\n   runs at each rank: " + ", ".join(f"rank {k}: {v}" for k, v in sorted(tally.items())))
    print(f"   runs with rank >= 3 AND at least four corners: {n34}")
    print(f"RESULT 35c: best rank {best} -> {'SKELETON SURVIVES (rank 3)' if n34 > 0 else 'SKELETON CHANGES (no run reaches rank 3 with four or more corners)'}")


if __name__ == "__main__":
    arg = sys.argv[1]
    print(f"D3 route {arg}.  Prereg: preregs/D3_route35_prereg.md\n")
    if not harness():
        sys.exit(0)
    {"35a": part_a, "35b": part_b, "35c": part_c}[arg]()
