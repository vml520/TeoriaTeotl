#!/usr/bin/env python3
"""D4 route 8, a post hoc consequence (not a verdict): where the surviving reading (V1, compounding per direction) departs from the
textbook geometry -- the horizon and the photon ring, in isotropic coordinates (m = GM/c^2 = 1).
Photon ring: the circular null orbit extremises b^2 = B r^2 / A; its shadow size is that b. Standalone. Runtime: instant.
"""
import numpy as np
from scipy.optimize import minimize_scalar

V1 = (lambda r: np.exp(-2 / r), lambda r: np.exp(2 / r))
C = (lambda r: ((1 - 0.5 / r) / (1 + 0.5 / r)) ** 2, lambda r: (1 + 0.5 / r) ** 4)
for name, (A, B) in (("V1 compounding, per direction", V1), ("C  textbook (Schwarzschild, isotropic)", C)):
    res = minimize_scalar(lambda r: np.sqrt(B(r) * r * r / A(r)), bounds=(0.6, 20), method="bounded", options={"xatol": 1e-12})
    hz = "none (A > 0 for every r > 0)" if name.startswith("V1") else "r = 0.5 m (A = 0)"
    print(f"{name}: horizon {hz}; photon ring at r = {res.x:.6f} m, shadow impact parameter b = {res.fun:.6f} m")
b1 = minimize_scalar(lambda r: np.sqrt(V1[1](r) * r * r / V1[0](r)), bounds=(0.6, 20), method="bounded", options={"xatol": 1e-12}).fun
print(f"\nratio of shadow sizes, V1 / textbook: {b1 / (3 * np.sqrt(3)):.5f}  (textbook 3 sqrt 3 = {3 * np.sqrt(3):.6f}; V1 analytic 2e = {2 * np.e:.6f})")
