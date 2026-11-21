# Covariant phase POVM on a d-dim truncation: E(theta) = (d/2pi)|theta><theta|, |theta> = d^-1/2 sum_n e^{in theta}|n>.
# Discretised on K equally spaced angles with weight 2pi/K: sum_k (d/K)|theta_k><theta_k| = 1 exactly when K >= d.
import numpy as np
for d in (8, 16, 32, 64):
    for K in (d, 2*d):
        n = np.arange(d)
        th = 2*np.pi*np.arange(K)/K
        V = np.exp(1j*np.outer(n, th))/np.sqrt(d)          # columns are |theta_k>
        S = (d/K) * V @ V.conj().T
        print(f"d={d:3d} K={K:4d}  max|sum E - 1| = {np.abs(S-np.eye(d)).max():.2e}")
