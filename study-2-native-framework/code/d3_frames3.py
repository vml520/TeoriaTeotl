#!/usr/bin/env python3
"""D3, routes 28-30 -- frames whose spin varies on its own vs the native rigid body; the untwisted still count; the weak
extra direction (second order, jitter, or first order?).

Pre-registration: ../preregs/D3_routes28_30_prereg.md (registered 2026-11-24, before this script).
Usage: python3 d3_frames3.py 28I | 28N | 29a | 29b | 30p | 30f | 30u
Measurement: route 25's rate-driven dimension (d3_frames2.py), copied unchanged. Standalone. Runtime: 10-30 min per part.

RUN NOTE (2026-11-24, after the runs of record; code unchanged):
  Route 28: arm N (native rigid body) 3 still and 3 moving -- rates explain 0.999-1.000, zero residual, even when the mean axis
    wandered completely (alignment 0.002). Arm I (independent spin) moving 4; still UNRESOLVED [4, 3] -- the fourth sits at the
    counting threshold (0.015 vs 2 x 0.0075) at sigma 0.02 and below it at 0.05.
  Route 29: untwisted a-still 4, a-moving 4, b-still 4 (linear theory predicted 3 still; rate-number rule 4).
  Route 30: p JITTER-DRIVEN (7.82; but both sigma points were below 2 x floor), f JITTER-DRIVEN (4.25; all points 2.0-2.2 x floor),
    u UNCLEAR (both sigma points below the floor). Verdicts: p SURVIVES, f SURVIVES, u UNDECIDED.
  ⚠ CODE/PREREG MISMATCH: the in-R label prints "FIRST ORDER" for any growth < 1.6, but in all three subjects rho FELL 4.5-20x
    when R doubled; the registered "changes by less than 1.6x" does not cover that, so the in-R outcome is OUTSIDE the registered
    categories (the extra direction does not grow with the rates). The verdicts above rest on the sigma readout.
  OVERALL: NEITHER rule supported (linear theory fails on the untwisted still arms; the rate-number rule on frame-with-spin still at
    sigma 0.05 and on route 30). POST HOC, NOT COUNTED: across 15 arms of three clock types the extra direction's relative size tracks
    the mean state's wander (1 - alignment), Spearman 0.93 -- moving arms at low jitter have large wander and large extra directions.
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


# ------------------------------------------------------------------------------------------------ measurement (route 25's)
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


def arm_result(name, ks, linear, ratenum):
    res = ks[0] if (ks[0] is not None and ks[0] == ks[1]) else "UNRESOLVED"
    print(f"   ==> {name}: {res}  (per setting {ks}; linear theory predicts {linear}, rate-number rule {ratenum})\n")
    return res


# ------------------------------------------------------------------------------------------------ frames
def qmul(a, b):
    w1, x1, y1, z1 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    w2, x2, y2, z2 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2, w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
                     w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2, w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2], axis=-1)


def rotq(v):
    a = np.linalg.norm(v, axis=-1, keepdims=True)
    return np.concatenate([np.cos(a / 2), (v / np.maximum(a, 1e-15)) * np.sin(a / 2)], axis=-1)


def body_z(q):
    w, x, y, z = q[:, 0], q[:, 1], q[:, 2], q[:, 3]
    return np.stack([2 * (x * z + w * y), 2 * (y * z - w * x), 1 - 2 * (x * x + y * y)], axis=1)


def couple_frames(q, J, sigma, rng):
    Qm = q @ q.T
    F = (J / N) * (((8.0 / 3.0) * Qm) @ q); F -= (F * q).sum(1)[:, None] * q
    xi = sigma * rng.standard_normal((N, 4)); xi -= (xi * q).sum(1)[:, None] * q
    return unit(q + F + xi)


def track_axis(state, q):
    m = unit(body_z(q).sum(0))
    if state["prev"] is not None:
        state["path"] += float(np.arccos(np.clip(m @ state["prev"], -1, 1)))
    state["prev"] = m; state["sum"] += m; state["c"] += 1


def axis_text(st):
    return f"mean axis: path {st['path']:.1f} rad, alignment {np.linalg.norm(st['sum']) / max(st['c'], 1):.3f}"


def run_spin(dw, ds, com_space, com_spin, J, sigma, rng):
    """Arm I: R <- exp(w_i) R exp((com_spin + s_i) z_body); quaternion q <- step_space * q * step_body."""
    ss = rotq(dw + com_space)
    sb = rotq(np.c_[np.zeros(N), np.zeros(N), ds + com_spin])
    q = unit(rng.standard_normal((N, 4)))
    acc = np.zeros((N, N)); c = 0; st = dict(prev=None, path=0.0, sum=np.zeros(3), c=0)
    for t in range(BURN + T):
        q = unit(qmul(qmul(ss, q), sb))
        q = couple_frames(q, J, sigma, rng)
        if t >= BURN and (t - BURN) % 4 == 0:
            acc += (4 * (q @ q.T) ** 2 - 1) / 3; c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            track_axis(st, q)
    return acc / c, axis_text(st)


def run_top(dL, Lc, J, sigma, rng):
    """Arm N: the native flat-disk top (I = 1:1:2), w = L - (L.n)n/2, route 22's model."""
    L = dL + Lc
    q = unit(rng.standard_normal((N, 4)))
    acc = np.zeros((N, N)); c = 0; st = dict(prev=None, path=0.0, sum=np.zeros(3), c=0)
    for t in range(BURN + T):
        nz = body_z(q)
        om = L - 0.5 * (L * nz).sum(1)[:, None] * nz
        q = unit(qmul(rotq(om), q))
        q = couple_frames(q, J, sigma, rng)
        if t >= BURN and (t - BURN) % 4 == 0:
            acc += (4 * (q @ q.T) ** 2 - 1) / 3; c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            track_axis(st, q)
    return acc / c, axis_text(st)


# ------------------------------------------------------------------------------------------------ untwisted S1 x S2
def rodrigues(n, w):
    a = np.linalg.norm(w, axis=1, keepdims=True); k = w / np.maximum(a, 1e-15)
    return n * np.cos(a) + np.cross(k, n) * np.sin(a) + k * (k * n).sum(1)[:, None] * (1 - np.cos(a))


def run_ss(s, wv, J, sigma, rng, f, start):
    c0s, c3s = 1 - f, f
    if start == "sync":
        a = np.zeros(N); n = np.tile([0.0, 0.0, 1.0], (N, 1))
    else:
        a = rng.uniform(0, 2 * np.pi, N); n = unit(rng.standard_normal((N, 3)))
    acc = np.zeros((N, N)); c = 0; path = 0.0; mprev = None; msum = np.zeros(3); mc = 0
    for t in range(BURN + T):
        a = a + 0.2 + s
        n = unit(rodrigues(n, wv))
        z = np.exp(1j * a)
        Cm = np.real(np.outer(z, np.conj(z))); Sm = np.imag(np.outer(np.conj(z), z)); A = c0s + c3s * (n @ n.T)
        a = a + (J / N) * np.sum(A * Sm, axis=1) + sigma * rng.standard_normal(N)
        g = (J / N) * c3s * (Cm @ n); g -= (g * n).sum(1)[:, None] * n
        xi = sigma * rng.standard_normal((N, 3)); xi -= (xi * n).sum(1)[:, None] * n
        n = unit(n + g + xi)
        if t >= BURN and (t - BURN) % 4 == 0:
            z = np.exp(1j * a)
            acc += np.real(np.outer(z, np.conj(z))) * (c0s + c3s * (n @ n.T)); c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            m = unit(n.sum(0))
            if mprev is not None:
                path += float(np.arccos(np.clip(m @ mprev, -1, 1)))
            mprev = m; msum += m; mc += 1
    return acc / c, f"mean direction: path {path:.1f} rad, alignment {np.linalg.norm(msum) / mc:.3f}"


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


def run_ps(wu, wv, J, sigma, rng, common):
    u = cunit(rng.standard_normal((N, 2)) + 1j * rng.standard_normal((N, 2)))
    v = cunit(rng.standard_normal((N, 2)) + 1j * rng.standard_normal((N, 2)))
    Uu, Uv = su2(wu + common), su2(wv)
    acc = np.zeros((N, N)); c = 0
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
    return acc / c, "mean state: not tracked"


# ------------------------------------------------------------------------------------------------ routes 28 and 29
def demean(x):
    return x - x.mean(0)


def route28(part):
    cal = calibrate(np.random.default_rng(3899))
    print("calibration (uniform balls, N = 120): " + ", ".join(f"{k}D {v:.2f}" for k, v in cal.items()) + "\n")
    z3 = np.zeros((N, 3)); z1 = np.zeros(N)
    if part == "I":
        print("ARM I  frames whose spin varies on its own (rate numbers: space rate w, spin offset s)")
        ks = {"still": [], "moving": []}
        for i, (J, R, sig) in enumerate(SETTINGS):
            sd = 3800 + i; print(f" J = {J}, R = {R}, sigma = {sig}")
            Of, _ = run_spin(z3, z1, np.zeros(3), 0.2, J, sig, np.random.default_rng(sd))
            r2 = np.random.default_rng(sd + 100); dw = ball(N, 3, R, r2); ds = r2.uniform(-R, R, N)
            for arm, (w_, s_, cs) in (("still", (demean(dw), demean(ds), np.zeros(3))), ("moving", (dw, ds, np.array([0.0, 0.0, 0.2])))):
                O, mot = run_spin(w_, s_, cs, 0.2, J, sig, np.random.default_rng(sd))
                ks[arm].append(report(arm, Of, O, np.c_[w_, s_], cal, mot))
        arm_result("arm I still", ks["still"], 3, 4); arm_result("arm I moving", ks["moving"], 4, 4)
    else:
        print("ARM N  the native rigid body (flat disk, spin tied to L; rate numbers: dL)")
        ks = {"still": [], "moving": []}
        for i, (J, R, sig) in enumerate(SETTINGS):
            sd = 3810 + i; print(f" J = {J}, R = {R}, sigma = {sig}")
            dL = ball(N, 3, R, np.random.default_rng(sd + 100))
            for arm, (d_, Lc) in (("still", (demean(dL), np.zeros(3))), ("moving", (dL, np.array([0.0, 0.0, 0.2])))):
                Of, _ = run_top(z3, Lc, J, sig, np.random.default_rng(sd))
                O, mot = run_top(d_, Lc, J, sig, np.random.default_rng(sd))
                ks[arm].append(report(arm, Of, O, d_, cal, mot))
        arm_result("arm N still", ks["still"], 3, 3); arm_result("arm N moving", ks["moving"], 3, 3)


def route29(part):
    cal = calibrate(np.random.default_rng(3999))
    print("calibration (uniform balls, N = 120): " + ", ".join(f"{k}D {v:.2f}" for k, v in cal.items()) + "\n")
    z3 = np.zeros((N, 3)); z1 = np.zeros(N); R = 0.02
    if part == "a":
        print("ARM a  untwisted clock, f = 0.75, synchronised start, R = 0.02")
        ks = {"still": [], "moving": []}
        for i, sig in enumerate((0.02, 0.05)):
            sd = 3900 + i; print(f" J = 0.1, R = {R}, sigma = {sig}")
            Of, _ = run_ss(z1, z3, 0.1, sig, np.random.default_rng(sd), 0.75, "sync")
            r2 = np.random.default_rng(sd + 100); s = r2.uniform(-R, R, N); wv = ball(N, 3, R, r2)
            for arm, (s_, w_) in (("still", (demean(s), demean(wv))), ("moving", (s, wv))):
                O, mot = run_ss(s_, w_, 0.1, sig, np.random.default_rng(sd), 0.75, "sync")
                ks[arm].append(report(arm, Of, O, np.c_[s_, w_], cal, mot))
        arm_result("arm a still", ks["still"], 3, 4); arm_result("arm a moving", ks["moving"], 4, 4)
    else:
        print("ARM b-still  untwisted clock, f = 0.4, random start, R = 0.02, still")
        ks = []
        for i, sig in enumerate((0.02, 0.05)):
            sd = 3910 + i; print(f" J = 0.1, R = {R}, sigma = {sig}")
            Of, _ = run_ss(z1, z3, 0.1, sig, np.random.default_rng(sd), 0.4, "random")
            r2 = np.random.default_rng(sd + 100); s = demean(r2.uniform(-R, R, N)); wv = demean(ball(N, 3, R, r2))
            O, mot = run_ss(s, wv, 0.1, sig, np.random.default_rng(sd), 0.4, "random")
            ks.append(report("still", Of, O, np.c_[s, wv], cal, mot))
        arm_result("arm b still", ks, 3, 4)


# ------------------------------------------------------------------------------------------------ route 30
def rho_of(O, floor, rates, d):
    p = rates.shape[1]
    ev, vec = embed(O)
    X = vec[:, :p + 2] * np.sqrt(np.maximum(ev[:p + 2], 0))
    A = np.c_[rates, np.ones(len(rates))]
    Xh = A @ np.linalg.lstsq(A, X, rcond=None)[0]; Xh -= Xh.mean(0)
    eh = np.sort(np.linalg.eigvalsh(Xh.T @ Xh))[::-1][:p]
    return eh, float(eh[d] / np.mean(eh[:d])), float(eh[d] / floor)


def route30(part):
    z3 = np.zeros((N, 3)); z1 = np.zeros(N); J = 0.1
    base = np.random.default_rng(4000 + ord(part))
    if part == "p":
        name, d, R1 = "no selector, still", 5, 0.03
        bu, bv = demean(ball(N, 3, 1.0, base)), demean(ball(N, 3, 1.0, base)); B = np.c_[bu, bv]
        run = lambda X, sig, rng: run_ps(X[:, :3], X[:, 3:], J, sig, rng, np.zeros(3))[0]
        floor_run = lambda sig, rng: run_ps(z3, z3, J, sig, rng, np.zeros(3))[0]
    elif part == "f":
        name, d, R1 = "frame with an independent spin, still", 3, 0.03
        B = np.c_[demean(ball(N, 3, 1.0, base)), demean(base.uniform(-1, 1, N))]
        run = lambda X, sig, rng: run_spin(X[:, :3], X[:, 3], np.zeros(3), 0.2, J, sig, rng)[0]
        floor_run = lambda sig, rng: run_spin(z3, z1, np.zeros(3), 0.2, J, sig, rng)[0]
    else:
        name, d, R1 = "untwisted clock (f = 0.75, synchronised start), still", 3, 0.015
        B = np.c_[demean(base.uniform(-1, 1, N)), demean(ball(N, 3, 1.0, base))]
        run = lambda X, sig, rng: run_ss(X[:, 0], X[:, 1:], J, sig, rng, 0.75, "sync")[0]
        floor_run = lambda sig, rng: run_ss(z1, z3, J, sig, rng, 0.75, "sync")[0]
    print(f"ROUTE 30 subject {part}: {name}; vacuum dimension d = {d}; rho = e_(d+1) / mean(e_1..e_d)\n")
    seed = 4100 + ord(part)
    floors = {}
    for sig in (0.01, 0.02):
        Of = floor_run(sig, np.random.default_rng(seed))
        floors[sig] = embed(Of)[0][0]
        print(f"   floor sigma = {sig}: {floors[sig]:.5f} (one cloud: {'yes' if one_cloud(Of) else 'NO'})")
    res = {}
    for (R, sig) in ((R1, 0.01), (2 * R1, 0.01), (2 * R1, 0.02)):
        X = R * B
        O = run(X, sig, np.random.default_rng(seed))
        eh, rho, rel = rho_of(O, floors[sig], X, d)
        res[(R, sig)] = (rho, rel)
        print(f"   R = {R}, sigma = {sig}: mean overlap {np.mean(O):.3f}; rate-driven eigenvalues " + ", ".join(f"{e:.3g}" for e in eh)
              + f"; e_(d+1) = {eh[d]:.3g} = {rel:.2f} x floor; rho = {rho:.4f}")
    (r1, l1), (r2, l2), (r3, l3) = res[(R1, 0.01)], res[(2 * R1, 0.01)], res[(2 * R1, 0.02)]
    if l2 <= 2 and l1 <= 2:
        cr = "NO EXTRA DIRECTION"
    else:
        g = r2 / r1
        if l1 <= 2:
            cr = f"SECOND ORDER (growth >= {g:.2f}, a lower bound)" if g >= 2.5 else f"UNCLEAR (growth >= {g:.2f}, a lower bound)"
        else:
            cr = "SECOND ORDER" if g >= 2.5 else "FIRST ORDER" if g < 1.6 else "UNCLEAR"
            cr += f" (growth {g:.2f})"
    gs = r3 / r2
    cs = ("JITTER-DRIVEN" if gs >= 2.5 else "NOT JITTER-DRIVEN" if gs < 1.6 else "UNCLEAR") + f" (growth {gs:.2f})"
    survives = cr.startswith(("NO EXTRA", "SECOND")) or cs.startswith("JITTER")
    fails = cr.startswith("FIRST") and cs.startswith("NOT")
    print(f"\n   in R: {cr}\n   in sigma: {cs}")
    print(f"VERDICT route 30 subject {part}: linear theory {'SURVIVES' if survives else 'FAILS' if fails else 'UNDECIDED'}")


if __name__ == "__main__":
    arg = sys.argv[1]
    print(f"D3 route {arg}.  Prereg: preregs/D3_routes28_30_prereg.md\n")
    {"28": route28, "29": route29, "30": route30}[arg[:2]](arg[2])
