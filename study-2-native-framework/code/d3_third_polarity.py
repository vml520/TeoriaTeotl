#!/usr/bin/env python3
"""D3, routes 12 and 13 -- a third independent polarity: frames (SO(3)) and the full 2x2 matrix.

Pre-registration: ../preregs/D3_routes12_13_prereg.md (registered 2026-11-23, before this script).
Identical clocks, links grown from the overlap (w += eps (O - w), start 0), coupling -(J/N) sum w O, jitter sigma.
  route 12: frames R_i in SO(3) as unit quaternions q; O = Tr(R_i^T R_j)/3 = (4 (q_i.q_j)^2 - 1)/3.
  route 13: x_i in R^4 along (1, i sx, i sy, i sz); O = x_i.x_j / |x|^2.  13a |x| = 1 (S^3, nothing pinned);
            13b x0 = 0, x1..3 in double wells lam (x_k^2 - c_k^2)^2 (c^2 = 0.5, 0.3, 0.2); 13c all four (0.4, 0.3, 0.2, 0.1).
Polarity-aware distance d = sqrt(2 - 2 <O>). SKELETON = embedding rank 3 (persistent); SPACE = + correlation dimension 3.
Standalone. Runtime: a few minutes.

RUN NOTE (2026-11-23, after the run of record; code unchanged): route 12 FAIL -- grown links on frames select the Klein
  relation natively (thousands of pairs at O = -1/3, the half-turn), but only 2 or 3 of the 4 Klein frames formed
  (ranks 1, 2, 2; the third setting not persistent, 0.46); the tetrahedron (rank 3) never formed. Route 13: 13a two
  groups, rank 1 (as predicted); 13b signs hop (barriers ~0.02 too low for the jitter; persistence 0.94); 13c eight
  groups and rank 3 vs predicted 4, partly persistent (0.40), in a STATED potential -- unexplained, not a result.
"""
import numpy as np

N, SIGMA = 120, 0.05
BURN, T = 20000, 150000


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def run_frames(J, eps, rng):
    q = unit(rng.standard_normal((N, 4)))
    w = np.zeros((N, N))
    acc1 = np.zeros((N, N)); acc2 = np.zeros((N, N)); c1 = c2 = 0
    for t in range(BURN + T):
        Q = q @ q.T
        F = (J / N) * ((w * (8.0 / 3.0) * Q) @ q)
        F -= (F * q).sum(1)[:, None] * q
        xi = SIGMA * rng.standard_normal((N, 4)); xi -= (xi * q).sum(1)[:, None] * q
        q = unit(q + F + xi)
        Q = q @ q.T
        O = (4 * Q ** 2 - 1) / 3
        w += eps * (O - w)
        if t >= BURN:
            if t < BURN + T // 2:
                acc1 += O; c1 += 1
            else:
                acc2 += O; c2 += 1
    return acc1 / c1, acc2 / c2


def run_matrix(arm, J, eps, rng, lam=0.5):
    if arm == "13a":
        x = unit(rng.standard_normal((N, 4))); c2 = None
    elif arm == "13b":
        c2 = np.array([0.0, 0.5, 0.3, 0.2]); x = np.sqrt(c2)[None, :] * np.sign(rng.standard_normal((N, 4)))
    else:
        c2 = np.array([0.4, 0.3, 0.2, 0.1]); x = np.sqrt(c2)[None, :] * np.sign(rng.standard_normal((N, 4)))
    w = np.zeros((N, N))
    acc1 = np.zeros((N, N)); acc2 = np.zeros((N, N)); n1 = n2 = 0
    for t in range(BURN + T):
        nrm = (x ** 2).sum(1)
        F = (J / N) * (w @ x) / nrm[:, None]                       # downhill on -(J/N) sum w x_i.x_j/|x|^2 (leading part)
        if arm == "13a":
            F -= (F * x).sum(1)[:, None] * x
            xi = SIGMA * rng.standard_normal((N, 4)); xi -= (xi * x).sum(1)[:, None] * x
            x = unit(x + F + xi)
        else:
            F += -lam * 4 * (x ** 2 - c2[None, :]) * x               # double wells pin each |x_k| at c_k
            if arm == "13b":
                F[:, 0] = 0.0
            xi = SIGMA * rng.standard_normal((N, 4))
            if arm == "13b":
                xi[:, 0] = 0.0
            x = x + F + xi
        nrm = (x ** 2).sum(1)
        O = (x @ x.T) / np.sqrt(np.outer(nrm, nrm))
        w += eps * (O - w)
        if t >= BURN:
            if t < BURN + T // 2:
                acc1 += O; n1 += 1
            else:
                acc2 += O; n2 += 1
    return acc1 / n1, acc2 / n2


def analyse(O1, O2, label):
    O = 0.5 * (O1 + O2)
    off = ~np.eye(N, dtype=bool)
    d = np.sqrt(np.clip(2 - 2 * O, 0, None)); np.fill_diagonal(d, 0.0)
    Jc = np.eye(N) - np.ones((N, N)) / N
    ev = np.sort(np.linalg.eigvalsh(-0.5 * Jc @ (d ** 2) @ Jc))[::-1]
    rank = int(np.sum(ev > 0.05 * ev[0]))
    persist = float(np.max(np.abs(O1 - O2)[off]))
    vals = np.round(O[off], 1)
    u, cnt = np.unique(vals, return_counts=True)
    top = sorted(zip(cnt, u), reverse=True)[:6]
    # groups: connected components of O > 0.9
    adj = (O > 0.9) & off
    lab = -np.ones(N, int); g = 0
    for s in range(N):
        if lab[s] >= 0:
            continue
        st = [s]; lab[s] = g
        while st:
            a = st.pop()
            for b in np.nonzero(adj[a])[0]:
                if lab[b] < 0:
                    lab[b] = g; st.append(b)
        g += 1
    sizes = sorted(np.bincount(lab), reverse=True)
    rs = np.sort(d[off]); lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
    slope = (np.polyfit(np.log(np.linspace(lo, hi, 25)), np.log(np.maximum([np.sum(rs < r) for r in np.linspace(lo, hi, 25)], 1)), 1)[0]
             if (hi - lo > 1e-6 and lo > 0) else float("nan"))
    print(f"  {label}")
    print(f"    G1 groups (O > 0.9): {len(sizes)}, sizes {sizes[:10]};  most common pair overlaps (value x pairs): "
          + ", ".join(f"{v:+.1f} x{c // 2}" for c, v in top))
    print(f"    G2 embedding rank {rank} (top six " + ", ".join(f"{e:.3g}" for e in ev[:6]) + f");  persistence max |O_first - O_second| = {persist:.3f}")
    print(f"    G3 correlation dimension [{lo:.3f}, {hi:.3f}]: {slope:.2f}")
    return rank, persist, slope


def main():
    print("D3 routes 12 and 13 -- a third independent polarity.  Prereg: preregs/D3_routes12_13_prereg.md\n")
    print("=" * 100)
    print("ROUTE 12  frames (SO(3)); predicted from algebra: four equidistant groups (Klein four-group), rank 3")
    print("=" * 100)
    r12 = []
    for i, (J, eps) in enumerate([(0.1, 0.05), (0.1, 0.01), (0.3, 0.05)]):
        O1, O2 = run_frames(J, eps, np.random.default_rng(1200 + i))
        r12.append(analyse(O1, O2, f"J = {J}, eps_w = {eps}"))
    print()
    print("=" * 100)
    print("ROUTE 13  the full 2x2 matrix (quaternion form), J = 0.1, eps_w = 0.05")
    print("=" * 100)
    r13 = {}
    for i, (arm, txt) in enumerate([("13a", "13a nothing pinned (S^3, isotropic)  [native case; expected rank 1]"),
                                    ("13b", "13b traceless, |x_k| pinned at unequal values (stated anisotropic potential)  [predicted rank 3]"),
                                    ("13c", "13c all four pinned (stated anisotropic potential)  [predicted rank 4]")]):
        O1, O2 = run_matrix(arm, 0.1, 0.05, np.random.default_rng(1300 + i))
        r13[arm] = analyse(O1, O2, txt)
    print()
    print("=" * 100)
    sk12 = all(r[0] == 3 and r[1] < 0.1 for r in r12)
    sp12 = sk12 and all(2.7 <= r[2] <= 3.3 for r in r12)
    print(f"VERDICT route 12: {'SPACE' if sp12 else ('SKELETON (three independent relational directions)' if sk12 else 'FAIL')}   "
          f"ranks {[r[0] for r in r12]}, persistence {[round(r[1], 3) for r in r12]}")
    print(f"VERDICT route 13: 13a rank {r13['13a'][0]} (native) | 13b rank {r13['13b'][0]} (predicted 3; TIED if 3) | "
          f"13c rank {r13['13c'][0]} (predicted 4)")


if __name__ == "__main__":
    main()
