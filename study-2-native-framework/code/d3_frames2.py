#!/usr/bin/env python3
"""D3, routes 25-27 -- the twist test done cleanly; the no-selector count measured for uneven spreads; the double flip.

Pre-registration: ../preregs/D3_routes25_27_prereg.md (registered 2026-11-24, before this script).
Usage: python3 d3_frames2.py 25a | 25b | 25c | 26m | 26s | 27
Rate-driven dimension: eigenvalues of the rate-explained part of the signal coordinates above 2 x the floor (identical-rate
control), counted when the rates explain >= 80% of the signal. Standalone. Runtime: 10-25 minutes per part.

RUN NOTE (2026-11-24, after the runs of record; code unchanged since the pre-run smoke test):
  Route 25: CONTROL PASSES -- frames give 3 still and 3 moving, rates explain 0.999-1.000, zero nonlinear residual.
    Arm a (untwisted, f = 0.75, R = 0.05, synchronised start): UNRESOLVED still and moving -- the population does not hold one
    locked cloud (mean overlap 0.13-0.65; rates explain 0.10-0.62). Post hoc, not counted: still -> three strong + a weak fourth
    (11.8, 7.3, 6.12, 0.148); moving -> four comparable (5.5, 3.52, 2.88, 1.66).
    Arm b (untwisted, f = 0.4, R = 0.02, random start, moving): one cloud reached; k = 4 at both settings (rates explain 0.94-0.95).
  Route 26: reproduces route 24 exactly; moving 6, STILL 6 (predicted 5) -> not EXPLAINED; MORE THAN THREE. The still arm's sixth
    direction is weak (0.0261 vs floor 0.0058; 0.116 vs floor 0.0367) but above 2 x floor at both settings.
  HYPOTHESIS (continuum dimension = vacuum dimension): REFUTED by the registered rule (no selector, still: 6 on a 5-dim vacuum).
    Post hoc, not counted: every resolved count equals the number of rate numbers each clock carries (frames 3, untwisted 4,
    no selector 6).
  Route 27: TRAP CONFIRMED. G1 matches the algebra exactly (f = 0.4 leaves to one cloud; 0.6 / 0.75 / 0.9 stay at +0.2000 /
    +0.5000 / +0.8000). G2 held at sigma <= 0.1; at 0.2 both starts melt. G3: f = 0.3 and 0.5 -> one cloud 8/8; f = 0.6 -> double
    flip 7/8; f = 0.75 and 0.9 -> double flip 8/8.
"""
import sys

import numpy as np

N = 120
SETTINGS = [(0.1, 0.05, 0.02), (0.1, 0.05, 0.05)]
BURN, T = 20000, 100000


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def ball(n, dim, R, rng):
    return unit(rng.standard_normal((n, dim))) * (R * rng.uniform(0, 1, n) ** (1 / dim))[:, None]


# ------------------------------------------------------------------------------------------------ measurement
def embed(O):
    n = O.shape[0]
    d2 = np.clip(2 - 2 * O, 0, None); np.fill_diagonal(d2, 0.0)
    Jc = np.eye(n) - np.ones((n, n)) / n
    ev, vec = np.linalg.eigh(-0.5 * Jc @ d2 @ Jc)
    o = np.argsort(ev)[::-1]
    return ev[o], vec[:, o]


def corr_dim(X):
    D = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(-1))
    rs = np.sort(D[np.triu_indices(len(X), 1)])
    lo, hi = np.quantile(rs, 0.25), np.quantile(rs, 0.75)
    if hi - lo < 1e-12 or lo <= 0:
        return float("nan")
    g = np.linspace(lo, hi, 25)
    return float(np.polyfit(np.log(g), np.log(np.maximum([np.sum(rs < r) for r in g], 1)), 1)[0])


def calibrate(rng):
    return {k: float(np.mean([corr_dim(ball(N, k, 1.0, rng)) for _ in range(3)])) for k in range(1, 7)}


def groups(O, thr=0.9):
    n = O.shape[0]; adj = O > thr
    lab = -np.ones(n, int); g = 0
    for s0 in range(n):
        if lab[s0] >= 0:
            continue
        st = [s0]; lab[s0] = g
        while st:
            u = st.pop()
            for v in np.nonzero(adj[u] & (lab < 0))[0]:
                lab[v] = g; st.append(v)
        g += 1
    return sorted([np.nonzero(lab == k)[0] for k in range(g)], key=len, reverse=True)


def one_cloud(O):
    return len(groups(O)[0]) >= 0.9 * O.shape[0]


def measure(O, floor, rates, cal):
    ev, vec = embed(O)
    K = int(np.sum(ev > 2 * floor))
    out = dict(K=K, top=ev[:8], k=0, frac=float("nan"), eh=np.zeros(0), resid=0, cd=float("nan"), nearest=None)
    if K == 0:
        return out
    X = vec[:, :K] * np.sqrt(np.maximum(ev[:K], 0))
    A = np.c_[rates, np.ones(len(rates))]
    Xh = A @ np.linalg.lstsq(A, X, rcond=None)[0]
    Xh -= Xh.mean(0); Xc = X - X.mean(0)
    eh = np.sort(np.linalg.eigvalsh(Xh.T @ Xh))[::-1]
    er = np.sort(np.linalg.eigvalsh((Xc - Xh).T @ (Xc - Xh)))[::-1]
    cd = corr_dim(X)
    out.update(k=int(np.sum(eh > 2 * floor)), frac=float(np.sum(Xh ** 2) / np.sum(Xc ** 2)), eh=eh[:8],
               resid=int(np.sum(er > 2 * floor)), cd=cd, nearest=min(cal, key=lambda j: abs(cal[j] - cd)))
    return out


def report(tag, Of, O, rates, cal, motion):
    floor = embed(Of)[0][0]
    pre = one_cloud(Of)
    m = measure(O, floor, rates, cal)
    kk = m["k"] if (pre and m["frac"] >= 0.8) else None
    print(f"   {tag}: floor {floor:.4f} (control one cloud: {'yes' if pre else 'NO'}); mean overlap {np.mean(O):.3f}; {motion}")
    print(f"      signal rank {m['K']} (top " + ", ".join(f"{e:.3g}" for e in m["top"]) + ")")
    print(f"      rates explain {m['frac']:.3f} of the signal; rate-driven eigenvalues " + ", ".join(f"{e:.3g}" for e in m["eh"])
          + f" -> k = {m['k']}; nonlinear residual directions {m['resid']}")
    print(f"      old measure: correlation dimension {m['cd']:.2f} (nearest calibrated {m['nearest']}D)")
    print(f"      -> rate-driven dimension {kk if kk is not None else 'UNRESOLVED'}")
    return kk


def arm_result(name, ks):
    res = ks[0] if (ks[0] is not None and ks[0] == ks[1]) else "UNRESOLVED"
    print(f"   ==> {name}: {res}  (per setting {ks})\n")
    return res


# ------------------------------------------------------------------------------------------------ untwisted S1 x S2
def rodrigues(n, w):
    a = np.linalg.norm(w, axis=1, keepdims=True); k = w / np.maximum(a, 1e-15)
    return n * np.cos(a) + np.cross(k, n) * np.sin(a) + k * (k * n).sum(1)[:, None] * (1 - np.cos(a))


def step_ss(a, n, s, wv, J, sigma, rng, f):
    c0s, c3s = 1 - f, f
    a = a + 0.2 + s
    n = unit(rodrigues(n, wv))
    z = np.exp(1j * a)
    Cm = np.real(np.outer(z, np.conj(z))); Sm = np.imag(np.outer(np.conj(z), z)); A = c0s + c3s * (n @ n.T)
    a = a + (J / N) * np.sum(A * Sm, axis=1) + sigma * rng.standard_normal(N)
    g = (J / N) * c3s * (Cm @ n); g -= (g * n).sum(1)[:, None] * n
    xi = sigma * rng.standard_normal((N, 3)); xi -= (xi * n).sum(1)[:, None] * n
    n = unit(n + g + xi)
    return a, n


def inst_O(a, n, f):
    z = np.exp(1j * a)
    return np.real(np.outer(z, np.conj(z))) * ((1 - f) + f * (n @ n.T))


def run_ss(s, wv, J, sigma, rng, f, start):
    if start == "sync":
        a = np.zeros(N); n = np.tile([0.0, 0.0, 1.0], (N, 1))
    else:
        a = rng.uniform(0, 2 * np.pi, N); n = unit(rng.standard_normal((N, 3)))
    acc = np.zeros((N, N)); c = 0; path = 0.0; mprev = None; msum = np.zeros(3); mc = 0
    for t in range(BURN + T):
        a, n = step_ss(a, n, s, wv, J, sigma, rng, f)
        if t >= BURN and (t - BURN) % 4 == 0:
            acc += inst_O(a, n, f); c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            m = unit(n.sum(0))
            if mprev is not None:
                path += float(np.arccos(np.clip(m @ mprev, -1, 1)))
            mprev = m; msum += m; mc += 1
    return acc / c, f"mean direction: path {path:.1f} rad, alignment {np.linalg.norm(msum) / mc:.3f}"


# ------------------------------------------------------------------------------------------------ frames
def qmul(a, b):
    w1, x1, y1, z1 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    w2, x2, y2, z2 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2, w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
                     w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2, w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2], axis=-1)


def rotq(v):
    a = np.linalg.norm(v, axis=-1, keepdims=True)
    return np.concatenate([np.cos(a / 2), (v / np.maximum(a, 1e-15)) * np.sin(a / 2)], axis=-1)


def run_fr(du, common, J, sigma, rng):
    step = rotq(du + common)
    q = unit(rng.standard_normal((N, 4)))
    acc = np.zeros((N, N)); c = 0; path = 0.0; qprev = None
    for t in range(BURN + T):
        q = unit(qmul(step, q))
        Qm = q @ q.T
        F = (J / N) * (((8.0 / 3.0) * Qm) @ q); F -= (F * q).sum(1)[:, None] * q
        xi = sigma * rng.standard_normal((N, 4)); xi -= (xi * q).sum(1)[:, None] * q
        q = unit(q + F + xi)
        if t >= BURN and (t - BURN) % 4 == 0:
            acc += (4 * (q @ q.T) ** 2 - 1) / 3; c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            qb = np.linalg.eigh(q.T @ q)[1][:, -1]
            if qprev is not None:
                path += 2 * float(np.arccos(np.clip(abs(qb @ qprev), 0, 1)))
            qprev = qb
    return acc / c, f"mean frame: path {path:.1f} rad"


# ------------------------------------------------------------------------------------------------ no selector
def su2(w):
    a = np.linalg.norm(w, axis=1); k = w / np.maximum(a, 1e-15)[:, None]
    ca, sa = np.cos(a / 2), np.sin(a / 2)
    U = np.empty((len(w), 2, 2), complex)
    U[:, 0, 0] = ca - 1j * sa * k[:, 2]; U[:, 0, 1] = -1j * sa * (k[:, 0] - 1j * k[:, 1])
    U[:, 1, 0] = -1j * sa * (k[:, 0] + 1j * k[:, 1]); U[:, 1, 1] = ca + 1j * sa * k[:, 2]
    return U


def cunit(v):
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def bloch(x):
    p = np.conj(x[0]) * x[1]
    return np.array([2 * p.real, 2 * p.imag, abs(x[0]) ** 2 - abs(x[1]) ** 2])


def run_ps(wu, wv, J, sigma, rng, common):
    u = cunit(rng.standard_normal((N, 2)) + 1j * rng.standard_normal((N, 2)))
    v = cunit(rng.standard_normal((N, 2)) + 1j * rng.standard_normal((N, 2)))
    Uu, Uv = su2(wu + common), su2(wv)
    acc = np.zeros((N, N)); c = 0
    path = [0.0, 0.0]; prev = None; bsum = [np.zeros(3), np.zeros(3)]; bc = 0
    for t in range(BURN + T):
        u = np.einsum("nij,nj->ni", Uu, u); v = np.einsum("nij,nj->ni", Uv, v)
        Gu = np.conj(u) @ u.T
        Gv = np.conj(v) @ v.T
        fu = (J / N) * np.einsum("ji,jk->ik", Gv, u)
        fv = (J / N) * np.einsum("ji,jk->ik", Gu, v)
        fu -= np.real(np.sum(np.conj(u) * fu, 1))[:, None] * u
        fv -= np.real(np.sum(np.conj(v) * fv, 1))[:, None] * v
        xu = sigma * (rng.standard_normal((N, 2)) + 1j * rng.standard_normal((N, 2))) / np.sqrt(2)
        xv = sigma * (rng.standard_normal((N, 2)) + 1j * rng.standard_normal((N, 2))) / np.sqrt(2)
        u = cunit(u + fu + xu); v = cunit(v + fv + xv)
        if t >= BURN and (t - BURN) % 4 == 0:
            Gu = np.conj(u) @ u.T; Gv = np.conj(v) @ v.T
            acc += np.real(Gu * Gv.T); c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            Ul, _, Vh = np.linalg.svd((u.T @ np.conj(v)) / N)
            b = (bloch(Ul[:, 0]), bloch(np.conj(Vh[0, :])))
            if prev is not None:
                for j in (0, 1):
                    path[j] += float(np.arccos(np.clip(b[j] @ prev[j], -1, 1)))
            prev = b; bsum[0] += b[0]; bsum[1] += b[1]; bc += 1
    return acc / c, (f"mean state: u-axis path {path[0]:.1f} rad, alignment {np.linalg.norm(bsum[0]) / bc:.3f}; "
                     f"v-axis path {path[1]:.1f} rad, alignment {np.linalg.norm(bsum[1]) / bc:.3f}")


# ------------------------------------------------------------------------------------------------ routes
def route25(part):
    cal = calibrate(np.random.default_rng(2599))
    print("calibration (uniform balls, N = 120): " + ", ".join(f"{k}D {v:.2f}" for k, v in cal.items()) + "\n")
    if part == "a":
        print("ARM a  untwisted clock, f = 0.75, synchronised start")
        ks = {"still": [], "moving": []}
        for i, (J, R, sig) in enumerate(SETTINGS):
            sd = 2500 + i
            print(f" J = {J}, R = {R}, sigma = {sig}")
            Of, _ = run_ss(np.zeros(N), np.zeros((N, 3)), J, sig, np.random.default_rng(sd), 0.75, "sync")
            r2 = np.random.default_rng(sd + 100)
            s = r2.uniform(-R, R, N); wv = ball(N, 3, R, r2)
            for arm, (ss, ww) in (("still", (s - s.mean(), wv - wv.mean(0))), ("moving", (s, wv))):
                O, mot = run_ss(ss, ww, J, sig, np.random.default_rng(sd), 0.75, "sync")
                ks[arm].append(report(arm, Of, O, np.c_[ss, ww], cal, mot))
        st = arm_result("arm a still", ks["still"]); mv = arm_result("arm a moving", ks["moving"])
        reading = ("TWIST NOT NEEDED" if (st == 3 and mv == 3) else "THE TWIST FIXES THE COUNT" if (st == 3 and mv == 4)
                   else "TWIST ESSENTIAL" if st == 2 else f"other (still {st}, moving {mv})")
        print(f"READING arm a: {reading}")
    elif part == "b":
        print("ARM b  untwisted clock, f = 0.4, random start (no trap)")
        ks = []
        for i, (J, R, sig) in enumerate([(0.1, 0.02, 0.02), (0.1, 0.02, 0.05)]):
            sd = 2520 + i
            print(f" J = {J}, R = {R}, sigma = {sig}")
            Of, _ = run_ss(np.zeros(N), np.zeros((N, 3)), J, sig, np.random.default_rng(sd), 0.4, "random")
            r2 = np.random.default_rng(sd + 100)
            s = r2.uniform(-R, R, N); wv = ball(N, 3, R, r2)
            O, mot = run_ss(s, wv, J, sig, np.random.default_rng(sd), 0.4, "random")
            ks.append(report("moving", Of, O, np.c_[s, wv], cal, mot))
        arm_result("arm b moving", ks)
    else:
        print("ARM c  CONTROL with a known answer: frames")
        ks = {"still": [], "moving": []}
        for i, (J, R, sig) in enumerate(SETTINGS):
            sd = 2540 + i
            print(f" J = {J}, R = {R}, sigma = {sig}")
            Of, _ = run_fr(np.zeros((N, 3)), np.zeros(3), J, sig, np.random.default_rng(sd))
            du = ball(N, 3, R, np.random.default_rng(sd + 100))
            for arm, (dd, com) in (("still", (du - du.mean(0), np.zeros(3))), ("moving", (du, np.array([0.0, 0.0, 0.2])))):
                O, mot = run_fr(dd, com, J, sig, np.random.default_rng(sd))
                ks[arm].append(report(arm, Of, O, dd, cal, mot))
        st = arm_result("arm c still", ks["still"]); mv = arm_result("arm c moving", ks["moving"])
        print(f"CONTROL: {'PASSES (3 and 3)' if (st == 3 and mv == 3) else 'FAILS -- the measurement is at fault; routes 25-26 are not read'}")


def route26(part):
    cal = calibrate(np.random.default_rng(2699))
    print("calibration (uniform balls, N = 120): " + ", ".join(f"{k}D {v:.2f}" for k, v in cal.items()) + "\n")
    expected = {0: (0.0058, 1.08), 1: (0.0365, 1.27)}
    ks = []
    for i, (J, R, sig) in enumerate(SETTINGS):
        sd = 2300 + 10 * 24 + i
        print(f" J = {J}, R = {R}, sigma = {sig}")
        r2 = np.random.default_rng(sd + 100)
        wu = ball(N, 3, R, r2); wv = ball(N, 3, R, r2)
        if part == "m":
            com = np.array([0, 0, 0.2])
            Of, _ = run_ps(np.zeros((N, 3)), np.zeros((N, 3)), J, sig, np.random.default_rng(sd), com)
            O, mot = run_ps(wu, wv, J, sig, np.random.default_rng(sd), com)
            fl, top = embed(Of)[0][0], embed(O)[0][0]
            same = (f"{fl:.4f}" == f"{expected[i][0]:.4f}") and (f"{top:.3g}" == f"{expected[i][1]:.3g}")
            print(f"   reproduces route 24 (floor {fl:.4f} vs {expected[i][0]}, top {top:.3g} vs {expected[i][1]}): {'yes' if same else 'NO'}")
            ks.append(report("moving", Of, O, np.c_[wu, wv], cal, mot))
        else:
            com = np.zeros(3)
            wu, wv = wu - wu.mean(0), wv - wv.mean(0)
            Of, _ = run_ps(np.zeros((N, 3)), np.zeros((N, 3)), J, sig, np.random.default_rng(sd), com)
            O, mot = run_ps(wu, wv, J, sig, np.random.default_rng(sd), com)
            ks.append(report("still", Of, O, np.c_[wu, wv], cal, mot))
    arm_result(f"route 26 {'moving' if part == 'm' else 'still'}", ks)


def flip_stats(a, n):
    m = np.linalg.eigh(n.T @ n)[1][:, -1]
    sg = np.sign(n @ m); sg[sg == 0] = 1
    return min(np.mean(sg > 0), np.mean(sg < 0)), abs(np.mean(sg * np.exp(1j * a)))


def double_flip_state():
    a = np.r_[np.zeros(N // 2), np.full(N // 2, np.pi)]
    n = np.r_[np.tile([0.0, 0.0, 1.0], (N // 2, 1)), np.tile([0.0, 0.0, -1.0], (N // 2, 1))]
    return a, n


def route27():
    z1, z3 = np.zeros(N), np.zeros((N, 3)); J = 0.1
    A_, B_ = slice(0, N // 2), slice(N // 2, N)
    print("G1  stability: from an exact 60/60 double flip + 1e-3 perturbation, no jitter, 20,000 ticks")
    g1 = {}
    for f in (0.4, 0.6, 0.75, 0.9):
        rng = np.random.default_rng(2700 + int(round(f * 100)))
        a, n = double_flip_state()
        a = a + 1e-3 * rng.standard_normal(N)
        p = 1e-3 * rng.standard_normal((N, 3)); p -= (p * n).sum(1)[:, None] * n; n = unit(n + p)
        for _ in range(20000):
            a, n = step_ss(a, n, z1, z3, J, 0.0, rng, f)
        O = inst_O(a, n, f)
        oab, oaa, obb = O[A_, B_].mean(), O[A_, A_].mean(), O[B_, B_].mean()
        phi, cons = flip_stats(a, n)
        g1[f] = abs(oab - (2 * f - 1)) < 0.01 and min(oaa, obb) > 0.99
        print(f"   f = {f}: mutual overlap {oab:+.4f} (2f-1 = {2 * f - 1:+.2f}); within groups {oaa:.4f}, {obb:.4f}; "
              f"flipped fraction {phi:.3f}, consistency {cons:.3f} -> {'STAYED' if g1[f] else 'LEFT'}")
    g1ok = (not g1[0.4]) and g1[0.6] and g1[0.75] and g1[0.9]
    print(f"   G1 {'matches the algebra' if g1ok else 'DIFFERS from the algebra'}\n")

    print("G2  persistence under jitter, f = 0.75, 60,000 ticks (end values averaged over the last 20,000)")
    f = 0.75; g2 = {}
    for sig in (0.02, 0.05, 0.1, 0.2):
        res = {}
        for start in ("double flip", "one cloud"):
            rng = np.random.default_rng(2750 + int(round(sig * 100)) + (1000 if start == "one cloud" else 0))
            a, n = double_flip_state() if start == "double flip" else (np.zeros(N), np.tile([0.0, 0.0, 1.0], (N, 1)))
            esc = None; ph = []; co = []; ov = []
            for t in range(60000):
                a, n = step_ss(a, n, z1, z3, J, sig, rng, f)
                if t % 500 == 0:
                    phi, cons = flip_stats(a, n)
                    if start == "double flip" and esc is None and phi < 0.05:
                        esc = t
                    if t >= 40000:
                        ph.append(phi); co.append(cons); ov.append(inst_O(a, n, f).mean())
            res[start] = (np.mean(ph), np.mean(co), np.mean(ov), esc)
        phi, cons, ovd, esc = res["double flip"]; ovc = res["one cloud"][2]
        cls = ("MELTED" if ovc < 0.5 else "ESCAPED" if (esc is not None and phi < 0.05) else
               "HELD" if (phi >= 0.3 and cons >= 0.5) else "UNCLEAR")
        g2[sig] = cls
        print(f"   sigma = {sig}: double-flip start: flipped fraction {phi:.3f}, consistency {cons:.3f}, mean overlap {ovd:.3f}, "
              f"escape tick {esc}; one-cloud control mean overlap {ovc:.3f} -> {cls}")
    g2ok = all(g2[s] == "HELD" for s in (0.02, 0.05, 0.1))
    print(f"   G2 {'held at sigma <= 0.1' if g2ok else 'did NOT hold at every sigma <= 0.1'}\n")

    print("G3  how often history falls in: 8 random starts per f, sigma = 0.02, 40,000 ticks")
    g3ok = True
    for f in (0.3, 0.5, 0.6, 0.75, 0.9):
        counts = {"one cloud": 0, "double flip": 0, "other": 0}; others = []
        for k in range(8):
            rng = np.random.default_rng(2800 + 10 * int(round(f * 100)) + k)
            a = rng.uniform(0, 2 * np.pi, N); n = unit(rng.standard_normal((N, 3)))
            acc = np.zeros((N, N)); c = 0
            for t in range(40000):
                a, n = step_ss(a, n, z1, z3, J, 0.02, rng, f)
                if t >= 30000 and t % 10 == 0:
                    acc += inst_O(a, n, f); c += 1
            Oav = acc / c; gs = groups(Oav); _, cons = flip_stats(a, n)
            if len(gs[0]) >= 0.9 * N:
                counts["one cloud"] += 1
            elif (len(gs) >= 2 and len(gs[1]) >= 0.1 * N and len(gs[0]) + len(gs[1]) >= 0.9 * N
                  and abs(Oav[np.ix_(gs[0], gs[1])].mean() - (2 * f - 1)) <= 0.1 and cons >= 0.5):
                counts["double flip"] += 1
            else:
                counts["other"] += 1; others.append([len(x) for x in gs[:4]])
        if f <= 0.5 and counts["double flip"] > 0:
            g3ok = False
        print(f"   f = {f}: " + ", ".join(f"{k} {v}" for k, v in counts.items()) + (f"; other group sizes {others}" if others else ""))
    print(f"   G3 {'no double flips at f <= 1/2' if g3ok else 'double flips found at f <= 1/2'}\n")
    print(f"VERDICT route 27: {'TRAP CONFIRMED' if (g1ok and g2ok and g3ok) else 'first differing gate: ' + ('G1' if not g1ok else 'G2' if not g2ok else 'G3')}")


if __name__ == "__main__":
    arg = sys.argv[1]
    print(f"D3 route {arg}.  Prereg: preregs/D3_routes25_27_prereg.md\n")
    if arg.startswith("25"):
        route25(arg[2])
    elif arg.startswith("26"):
        route26(arg[2])
    else:
        route27()
