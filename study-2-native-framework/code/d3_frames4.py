#!/usr/bin/env python3
"""D3, routes 31-32 -- the wander test (the mean state's wander set by a common turning tilted by beta); the native rigid body's
robustness (seeds, more clocks, stronger rates, more jitter).

Pre-registration: ../preregs/D3_routes31_32_prereg.md (registered 2026-11-24, before this script).
Usage: python3 d3_frames4.py 31s | 31u | 31p | 31n | 32a | 32b | 32c | 32d
Measures: route 25's rate-driven dimension k and route 30's rho = e_(d+1) / mean(e_1..e_d), copied unchanged except that the
clock count n is taken from the inputs (route 32b uses N = 240). Standalone. Runtime: 15-40 minutes per part.

RUN NOTE (2026-11-24, after the runs of record; the only change after registration was the pre-run e_4 amendment for the native
rigid body, made after a smoke test and recorded in the prereg):
  Route 32: ROBUST -- 18 of 18 runs lock and every one gives a clean 3 (e_4 = 1.00-1.86 x floor): four seeds, N = 240, R = 0.08 and
    0.1, sigma = 0.05, still and moving (wander up to 0.999). At R = 0.1 the fourth direction rises toward the threshold (1.7-1.9 x).
  Route 31: by the registered rule REFUTED (u and p: rho(90)/rho(0) = 1.0). WHY: the manipulation did not take. For u and p the
    measured wander stayed 0.002-0.005 at every beta: the population swings its mean axis ONTO the turning axis within ~5,000 ticks
    of the 20,000-tick burn-in (d3_frames4_diag31.py: 90 deg -> 5.5 deg by t = 5,000), so the turning stops moving it. For n the
    aligned state is unstable under jitter (wander 0 without jitter, 0.74 within 2,000 ticks with it), so its wander was ~1 at
    every beta. The mechanism was therefore NOT tested for u and p. Where the wander did take (s at 90 deg: 0.887) rho rose 12x
    and k = 4; the native rigid body gave 3 with e_4 = 1.00-1.01 x floor at full wander, every beta.
"""
import sys

import numpy as np

BURN, T = 20000, 100000
BETAS = (0.0, 15.0, 45.0, 90.0)


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def ball(n, dim, R, rng):
    return unit(rng.standard_normal((n, dim))) * (R * rng.uniform(0, 1, n) ** (1 / dim))[:, None]


def demean(x):
    return x - x.mean(0)


def axis(beta):
    b = np.radians(beta)
    return np.array([np.sin(b), 0.0, np.cos(b)])


# ------------------------------------------------------------------------------------------------ measurement
def embed(O):
    n = O.shape[0]
    d2 = np.clip(2 - 2 * O, 0, None); np.fill_diagonal(d2, 0.0)
    Jc = np.eye(n) - np.ones((n, n)) / n
    ev, vec = np.linalg.eigh(-0.5 * Jc @ d2 @ Jc)
    o = np.argsort(ev)[::-1]
    return ev[o], vec[:, o]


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


def measure_k(O, floor, rates):
    ev, vec = embed(O)
    K = int(np.sum(ev > 2 * floor))
    if K == 0:
        return 0, float("nan")
    X = vec[:, :K] * np.sqrt(np.maximum(ev[:K], 0))
    A = np.c_[rates, np.ones(len(rates))]
    Xh = A @ np.linalg.lstsq(A, X, rcond=None)[0]
    Xh -= Xh.mean(0); Xc = X - X.mean(0)
    eh = np.sort(np.linalg.eigvalsh(Xh.T @ Xh))[::-1]
    return int(np.sum(eh > 2 * floor)), float(np.sum(Xh ** 2) / np.sum(Xc ** 2))


def rho_of(O, floor, rates, d):
    p = rates.shape[1]
    ev, vec = embed(O)
    X = vec[:, :p + 2] * np.sqrt(np.maximum(ev[:p + 2], 0))
    A = np.c_[rates, np.ones(len(rates))]
    Xh = A @ np.linalg.lstsq(A, X, rcond=None)[0]; Xh -= Xh.mean(0)
    eh = np.sort(np.linalg.eigvalsh(Xh.T @ Xh))[::-1][:p]
    # amended before any run: with only d rate numbers (the native rigid body) the rate-driven part has no (d+1)-th
    # direction, so e_(d+1) is the (d+1)-th EMBEDDING eigenvalue -- any direction beyond d, rate-driven or not
    ed1 = eh[d] if p > d else ev[d]
    return eh, float(ed1 / np.mean(eh[:d])), float(ed1 / floor)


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
    n = len(q)
    F = (J / n) * (((8.0 / 3.0) * (q @ q.T)) @ q); F -= (F * q).sum(1)[:, None] * q
    xi = sigma * rng.standard_normal((n, 4)); xi -= (xi * q).sum(1)[:, None] * q
    return unit(q + F + xi)


def start_frames(n, start, rng):
    if start == "sync":
        return np.tile([1.0, 0.0, 0.0, 0.0], (n, 1))
    return unit(rng.standard_normal((n, 4)))


class Axis:
    def __init__(self):
        self.s = np.zeros(3); self.c = 0

    def add(self, v):
        self.s += unit(v.sum(0)); self.c += 1

    def wander(self):
        return 1 - np.linalg.norm(self.s) / max(self.c, 1)


def run_spin(dw, ds, com_space, J, sigma, rng, start):
    n = len(dw)
    ss = rotq(dw + com_space); sb = rotq(np.c_[np.zeros(n), np.zeros(n), ds + 0.2])
    q = start_frames(n, start, rng); acc = np.zeros((n, n)); c = 0; ax = Axis()
    for t in range(BURN + T):
        q = unit(qmul(qmul(ss, q), sb))
        q = couple_frames(q, J, sigma, rng)
        if t >= BURN and (t - BURN) % 4 == 0:
            acc += (4 * (q @ q.T) ** 2 - 1) / 3; c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            ax.add(body_z(q))
    return acc / c, ax.wander()


def run_top(dL, Lc, J, sigma, rng, start):
    n = len(dL); L = dL + Lc
    q = start_frames(n, start, rng); acc = np.zeros((n, n)); c = 0; ax = Axis()
    for t in range(BURN + T):
        nz = body_z(q)
        q = unit(qmul(rotq(L - 0.5 * (L * nz).sum(1)[:, None] * nz), q))
        q = couple_frames(q, J, sigma, rng)
        if t >= BURN and (t - BURN) % 4 == 0:
            acc += (4 * (q @ q.T) ** 2 - 1) / 3; c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            ax.add(body_z(q))
    return acc / c, ax.wander()


# ------------------------------------------------------------------------------------------------ untwisted S1 x S2
def rodrigues(n, w):
    a = np.linalg.norm(w, axis=1, keepdims=True); k = w / np.maximum(a, 1e-15)
    return n * np.cos(a) + np.cross(k, n) * np.sin(a) + k * (k * n).sum(1)[:, None] * (1 - np.cos(a))


def run_ss(s, wv, J, sigma, rng, f=0.75):
    m = len(s); c0s, c3s = 1 - f, f
    a = np.zeros(m); nv = np.tile([0.0, 0.0, 1.0], (m, 1)); acc = np.zeros((m, m)); c = 0; ax = Axis()
    for t in range(BURN + T):
        a = a + 0.2 + s
        nv = unit(rodrigues(nv, wv))
        z = np.exp(1j * a)
        Cm = np.real(np.outer(z, np.conj(z))); Sm = np.imag(np.outer(np.conj(z), z)); A = c0s + c3s * (nv @ nv.T)
        a = a + (J / m) * np.sum(A * Sm, axis=1) + sigma * rng.standard_normal(m)
        g = (J / m) * c3s * (Cm @ nv); g -= (g * nv).sum(1)[:, None] * nv
        xi = sigma * rng.standard_normal((m, 3)); xi -= (xi * nv).sum(1)[:, None] * nv
        nv = unit(nv + g + xi)
        if t >= BURN and (t - BURN) % 4 == 0:
            z = np.exp(1j * a)
            acc += np.real(np.outer(z, np.conj(z))) * (c0s + c3s * (nv @ nv.T)); c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            ax.add(nv)
    return acc / c, ax.wander()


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


def run_ps(wu, wv, common_u, J, sigma, rng):
    m = len(wu)
    u = np.tile(np.array([1.0 + 0j, 0j]), (m, 1)); v = u.copy()
    Uu, Uv = su2(wu + common_u), su2(wv)
    acc = np.zeros((m, m)); c = 0; bs = [np.zeros(3), np.zeros(3)]; bc = 0
    for t in range(BURN + T):
        u = np.einsum("nij,nj->ni", Uu, u); v = np.einsum("nij,nj->ni", Uv, v)
        Gu = np.conj(u) @ u.T; Gv = np.conj(v) @ v.T
        fu = (J / m) * np.einsum("ji,jk->ik", Gv, u)
        fv = (J / m) * np.einsum("ji,jk->ik", Gu, v)
        fu -= np.real(np.sum(np.conj(u) * fu, 1))[:, None] * u
        fv -= np.real(np.sum(np.conj(v) * fv, 1))[:, None] * v
        xu = sigma * (rng.standard_normal((m, 2)) + 1j * rng.standard_normal((m, 2))) / np.sqrt(2)
        xv = sigma * (rng.standard_normal((m, 2)) + 1j * rng.standard_normal((m, 2))) / np.sqrt(2)
        u = cunit(u + fu + xu); v = cunit(v + fv + xv)
        if t >= BURN and (t - BURN) % 4 == 0:
            Gu = np.conj(u) @ u.T; Gv = np.conj(v) @ v.T
            acc += np.real(Gu * Gv.T); c += 1
        if t >= BURN and (t - BURN) % 100 == 0:
            Ul, _, Vh = np.linalg.svd((u.T @ np.conj(v)) / m)
            bs[0] += bloch(Ul[:, 0]); bs[1] += bloch(np.conj(Vh[0, :])); bc += 1
    return acc / c, 1 - min(np.linalg.norm(bs[0]), np.linalg.norm(bs[1])) / bc


# ------------------------------------------------------------------------------------------------ route 31
def route31(part):
    N = 120; J = 0.1; sig = 0.02
    base = np.random.default_rng(4300 + ord(part)); seed = 4400 + ord(part)
    z3 = np.zeros((N, 3)); z1 = np.zeros(N)
    if part == "s":
        name, d = "frame with an independent spin", 3
        dw, ds = demean(ball(N, 3, 0.05, base)), demean(base.uniform(-0.05, 0.05, N)); X = np.c_[dw, ds]
        run = lambda e, rates: run_spin(rates[:, :3], rates[:, 3], 0.2 * e, J, sig, np.random.default_rng(seed), "sync")
        Z = np.zeros((N, 4))
    elif part == "u":
        name, d = "untwisted clock, f = 0.75", 3
        s, wv = demean(base.uniform(-0.02, 0.02, N)), demean(ball(N, 3, 0.02, base)); X = np.c_[s, wv]
        run = lambda e, rates: run_ss(rates[:, 0], rates[:, 1:] + 0.2 * e, J, sig, np.random.default_rng(seed))
        Z = np.zeros((N, 4))
    elif part == "p":
        name, d = "no selector", 5
        X = np.c_[demean(ball(N, 3, 0.05, base)), demean(ball(N, 3, 0.05, base))]
        run = lambda e, rates: run_ps(rates[:, :3], rates[:, 3:], 0.2 * e, J, sig, np.random.default_rng(seed))
        Z = np.zeros((N, 6))
    else:
        name, d = "native rigid body", 3
        X = demean(ball(N, 3, 0.05, base))
        run = lambda e, rates: run_top(rates, 0.2 * e, J, sig, np.random.default_rng(seed), "sync")
        Z = np.zeros((N, 3))
    print(f"ROUTE 31 clock {part}: {name}; d = {d}; synchronised start; common turning 0.2 about (sin b, 0, cos b)\n")
    rows = []
    for beta in BETAS:
        e = axis(beta)
        Of, _ = run(e, Z); floor = embed(Of)[0][0]; pre = one_cloud(Of)
        O, wander = run(e, X)
        k, frac = measure_k(O, floor, X)
        eh, rho, rel = rho_of(O, floor, X, d)
        kk = k if (pre and frac >= 0.8) else None
        rows.append((beta, kk, rho, rel, wander))
        print(f"   beta = {beta:4.0f}: set wander {1 - np.cos(np.radians(beta)):.3f}, measured wander {wander:.3f}; floor {floor:.4f} "
              f"(one cloud {'yes' if pre else 'NO'}); mean overlap {np.mean(O):.3f}; explained {frac:.3f}; k = {kk}")
        print(f"      rate-driven eigenvalues " + ", ".join(f"{x:.3g}" for x in eh) + f"; e_(d+1) = {rel:.2f} x floor; rho = {rho:.4f}")
    rhos = [r[2] for r in rows]
    if part == "n":
        ok = all(r[1] == 3 and r[3] <= 2 for r in rows)
        bad = any(r[1] == 4 for r in rows)
        print(f"\nRESULT clock n: k = 3 and e_4 <= 2 x floor at every beta: {'YES' if ok else 'NO'}; k = 4 at some beta: {'YES' if bad else 'no'}")
    else:
        mono = all(rhos[i + 1] >= rhos[i] for i in range(3))
        grow = rhos[3] / rhos[0]
        k90 = rows[3][1]
        ok = mono and grow >= 5 and k90 == d + 1
        bad = grow < 2
        print(f"\nRESULT clock {part}: rho non-decreasing in beta: {'yes' if mono else 'NO'}; rho(90)/rho(0) = {grow:.1f}; "
              f"k(90) = {k90} (d + 1 = {d + 1}) -> {'meets' if ok else 'REFUTES' if bad else 'does not meet'} the confirmation clause")


# ------------------------------------------------------------------------------------------------ route 32
def native_config(label, N, R, sig, seed, J=0.1):
    z3 = np.zeros((N, 3)); out = []
    dL = ball(N, 3, R, np.random.default_rng(seed + 50))
    for arm, (d_, Lc) in (("still", (demean(dL), np.zeros(3))), ("moving", (dL, np.array([0.0, 0.0, 0.2])))):
        Of, _ = run_top(z3, Lc, J, sig, np.random.default_rng(seed), "random")
        floor = embed(Of)[0][0]; pre = one_cloud(Of)
        O, wander = run_top(d_, Lc, J, sig, np.random.default_rng(seed), "random")
        k, frac = measure_k(O, floor, d_)
        eh, rho, rel = rho_of(O, floor, d_, 3)
        locks = pre and frac >= 0.8
        good = locks and k == 3 and rel <= 2
        out.append((locks, good))
        print(f"   {label} {arm}: N = {N}, R = {R}, sigma = {sig}, seed {seed}: floor {floor:.4f} (one cloud {'yes' if pre else 'NO'}); "
              f"mean overlap {np.mean(O):.3f}; explained {frac:.3f}; wander {wander:.3f}")
        print(f"      k = {k}; rate-driven eigenvalues " + ", ".join(f"{x:.3g}" for x in eh) + f"; e_4 = {rel:.2f} x floor -> "
              + ("DOES NOT LOCK" if not locks else "3, clean" if good else "NOT 3 / extra direction"))
    return out


def route32(part):
    print(f"ROUTE 32 part {part}: the native rigid body (flat disk, I = 1:1:2), random start\n")
    res = []
    if part == "a":
        for sd in (4501, 4502, 4503, 4504):
            res += native_config("32a", 120, 0.05, 0.02, sd)
    elif part == "b":
        res += native_config("32b", 240, 0.05, 0.02, 4511)
    elif part == "c":
        for R in (0.08, 0.1):
            res += native_config("32c", 120, R, 0.02, 4521)
    else:
        for sd in (4531, 4532):
            res += native_config("32d", 120, 0.05, 0.05, sd)
    locked = [g for (lk, g) in res if lk]
    print(f"\nRESULT part {part}: {len(locked)} of {len(res)} runs lock; of those, {sum(locked)} give a clean 3"
          + ("" if locked else " -- no run of this kind locks"))


if __name__ == "__main__":
    arg = sys.argv[1]
    print(f"D3 route {arg}.  Prereg: preregs/D3_routes31_32_prereg.md\n")
    (route31 if arg.startswith("31") else route32)(arg[2])
