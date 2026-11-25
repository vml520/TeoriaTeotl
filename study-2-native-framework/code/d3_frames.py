#!/usr/bin/env python3
"""D3, routes 22-24 -- what the frames are: native frame dynamics; the twist test; no selector.

Pre-registration: ../preregs/D3_routes22_24_prereg.md (registered 2026-11-24, before this script).
Usage: python3 d3_frames.py 22 | 23 | 24.  Floor-aware signal rank (2 x an identical-rate control's largest eigenvalue);
signal-subspace correlation dimension calibrated on uniform balls of dimension 1..6 (same N).
Standalone. Runtime: several minutes per route.

RUN NOTE (2026-11-24, after the runs of record; a harmless "* 0" leftover term in run24's force was removed BEFORE the first run):
  Route 22: continuum dimension 3 at both settings (signal rank 3; 1.91 / 1.96 against the calibrated 3D ball 1.98) -- the
  frame's three survive its own native motion (precessing flat-disk tops).
  Route 23: UNRESOLVED. The identical-rate floor control never formed one cloud: it froze into TWO groups (75 + 45) with mutual
  overlap +0.49 -- the DOUBLE FLIP (phase + pi AND direction reversed), which the product overlap scores 2f - 1 = +0.5 and holds
  for the whole run (d3_frames_diag23.py). The floor is therefore not a jitter floor; the twist was not tested as registered.
  Route 24: UNRESOLVED by the rule (signal rank 9 / 6 vs nearest calibrated 4D). POST HOC, NOT COUNTED: at least six
  eigenvalues stand well above the floor at both settings, and the dimension (2.63 / 2.35) exceeds the 3D ball's 1.97.
  Hypothesis (continuum dimension = vacuum dimension): not decided by the registered rule; nothing refutes it.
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


# ---------------------------------------------------------------- shared measurement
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


def measure(O, floor, cal):
    ev, vec = embed(O)
    k = int(np.sum(ev > 2 * floor))
    if k == 0:
        return 0, float("nan"), None, ev[:7]
    cd = corr_dim(vec[:, :k] * np.sqrt(np.maximum(ev[:k], 0)))
    nearest = min(cal, key=lambda j: abs(cal[j] - cd))
    return k, cd, nearest, ev[:7]


# ---------------------------------------------------------------- frames (quaternions)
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


def run22(dL, J, sigma, rng):
    L = dL + np.array([0.0, 0.0, 0.2])
    q = unit(rng.standard_normal((N, 4))); acc = np.zeros((N, N)); c = 0
    for t in range(BURN + T):
        nz = body_z(q)
        om = L - 0.5 * (L * nz).sum(1)[:, None] * nz               # free flat-disk top: I1 = I2 = 1, I3 = 2
        q = unit(qmul(rotq(om), q))
        Qm = q @ q.T
        F = (J / N) * (((8.0 / 3.0) * Qm) @ q); F -= (F * q).sum(1)[:, None] * q
        xi = sigma * rng.standard_normal((N, 4)); xi -= (xi * q).sum(1)[:, None] * q
        q = unit(q + F + xi)
        if t >= BURN and (t - BURN) % 4 == 0:
            acc += (4 * (q @ q.T) ** 2 - 1) / 3; c += 1
    return acc / c


# ---------------------------------------------------------------- untwisted S1 x S2 (f = 0.75)
def rodrigues(n, w):
    a = np.linalg.norm(w, axis=1, keepdims=True); k = w / np.maximum(a, 1e-15)
    return n * np.cos(a) + np.cross(k, n) * np.sin(a) + k * (k * n).sum(1)[:, None] * (1 - np.cos(a))


def run23(s, wv, J, sigma, rng, f=0.75):
    c0s, c3s = 1 - f, f
    a = rng.uniform(0, 2 * np.pi, N); n = unit(rng.standard_normal((N, 3))); acc = np.zeros((N, N)); c = 0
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
    return acc / c


# ---------------------------------------------------------------- no selector: rank-1 Psi = u v^+
def su2(w):
    a = np.linalg.norm(w, axis=1); k = w / np.maximum(a, 1e-15)[:, None]
    ca, sa = np.cos(a / 2), np.sin(a / 2)
    U = np.empty((len(w), 2, 2), complex)
    U[:, 0, 0] = ca - 1j * sa * k[:, 2]; U[:, 0, 1] = -1j * sa * (k[:, 0] - 1j * k[:, 1])
    U[:, 1, 0] = -1j * sa * (k[:, 0] + 1j * k[:, 1]); U[:, 1, 1] = ca + 1j * sa * k[:, 2]
    return U


def cunit(v):
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def run24(wu, wv, J, sigma, rng):
    u = cunit(rng.standard_normal((N, 2)) + 1j * rng.standard_normal((N, 2)))
    v = cunit(rng.standard_normal((N, 2)) + 1j * rng.standard_normal((N, 2)))
    Uu, Uv = su2(wu + np.array([0, 0, 0.2])), su2(wv)
    acc = np.zeros((N, N)); c = 0
    for t in range(BURN + T):
        u = np.einsum("nij,nj->ni", Uu, u); v = np.einsum("nij,nj->ni", Uv, v)
        Gu = np.conj(u) @ u.T          # Gu[i, j] = u_i^+ u_j
        Gv = np.conj(v) @ v.T
        fu = (J / N) * np.einsum("ji,jk->ik", Gv, u)                               # sum_j (v_j^+ v_i) u_j
        fv = (J / N) * np.einsum("ji,jk->ik", Gu, v)                               # sum_j (u_j^+ u_i) v_j
        fu -= np.real(np.sum(np.conj(u) * fu, 1))[:, None] * u
        fv -= np.real(np.sum(np.conj(v) * fv, 1))[:, None] * v
        xu = sigma * (rng.standard_normal((N, 2)) + 1j * rng.standard_normal((N, 2))) / np.sqrt(2)
        xv = sigma * (rng.standard_normal((N, 2)) + 1j * rng.standard_normal((N, 2))) / np.sqrt(2)
        u = cunit(u + fu + xu); v = cunit(v + fv + xv)
        if t >= BURN and (t - BURN) % 4 == 0:
            Gu = np.conj(u) @ u.T; Gv = np.conj(v) @ v.T
            acc += np.real(Gu * Gv.T); c += 1          # Re[(u_i^+ u_j)(v_j^+ v_i)]
    return acc / c


def main(route):
    rng = np.random.default_rng(2200 + route)
    cal = calibrate(rng)
    print(f"D3 route {route}.  Prereg: preregs/D3_routes22_24_prereg.md")
    print("calibration (uniform balls, N = 120): " + ", ".join(f"{k}D {v:.2f}" for k, v in cal.items()) + "\n")
    ks = []
    for i, (J, R, sig) in enumerate(SETTINGS):
        sd = 2300 + 10 * route + i
        if route == 22:
            Of = run22(np.zeros((N, 3)), J, sig, np.random.default_rng(sd))
            O = run22(ball(N, 3, R, np.random.default_rng(sd + 100)), J, sig, np.random.default_rng(sd))
        elif route == 23:
            Of = run23(np.zeros(N), np.zeros((N, 3)), J, sig, np.random.default_rng(sd))
            r2 = np.random.default_rng(sd + 100)
            O = run23(r2.uniform(-R, R, N), ball(N, 3, R, r2), J, sig, np.random.default_rng(sd))
        else:
            Of = run24(np.zeros((N, 3)), np.zeros((N, 3)), J, sig, np.random.default_rng(sd))
            r2 = np.random.default_rng(sd + 100)
            O = run24(ball(N, 3, R, r2), ball(N, 3, R, r2), J, sig, np.random.default_rng(sd))
        floor = embed(Of)[0][0]
        k, cd, nearest, ev = measure(O, floor, cal)
        dimk = k if (nearest == k) else None
        ks.append(dimk)
        print(f"J = {J}, R = {R}, sigma = {sig}: floor {floor:.4f}; mean overlap {np.mean(O):.3f}")
        print(f"   signal rank {k}; signal-subspace dimension {cd:.2f} (nearest calibrated: {nearest}D); top seven "
              + ", ".join(f"{e:.3g}" for e in ev))
        print(f"   -> continuum dimension {dimk if dimk is not None else 'unresolved (rank and calibration disagree)'}\n")
    final = ks[0] if (ks[0] is not None and ks[0] == ks[1]) else "unresolved"
    print(f"RESULT route {route}: continuum dimension {final}  (per setting {ks})")


if __name__ == "__main__":
    main(int(sys.argv[1]))
