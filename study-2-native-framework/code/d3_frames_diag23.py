#!/usr/bin/env python3
"""D3 route 23, diagnostic (post hoc, not a verdict) -- why the untwisted clock's floor control never formed one cloud.

Re-runs route 23's identical-rate floor control (setting 1, the same seed as the run of record, via d3_frames.run23) and
reports the groups of its time-averaged overlap (O > 0.9) and the mean overlap between them. For the product overlap
O = cos(da) ((1 - f) + f n.n), the DOUBLE FLIP (phase + pi and direction reversed) scores 2f - 1 = +0.5 at f = 0.75.
Runtime: about two minutes.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d3_frames as d  # noqa: E402

Of = d.run23(np.zeros(d.N), np.zeros((d.N, 3)), 0.1, 0.02, np.random.default_rng(2300 + 10 * 23 + 0))
adj = Of > 0.9
lab = -np.ones(d.N, int); g = 0
for s in range(d.N):
    if lab[s] >= 0:
        continue
    st = [s]; lab[s] = g
    while st:
        u = st.pop()
        for v in np.nonzero(adj[u] & (lab < 0))[0]:
            lab[v] = g; st.append(v)
    g += 1
groups = sorted([np.nonzero(lab == k)[0] for k in range(g)], key=len, reverse=True)
big = [x for x in groups if len(x) >= 5]
print("route 23 floor control, setting 1: groups (O > 0.9):", [len(x) for x in groups][:12], " total groups", len(groups))
print("mean overlap between the large groups (expected for the double flip at f = 0.75: 2f - 1 = +0.50):")
for a in big:
    print("   " + "  ".join(f"{Of[np.ix_(a, b)].mean():+.2f}" for b in big))
