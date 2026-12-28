"""Second control for test 3 of CHECKS.txt: how often a squashed MOTH falls under the highest ratio of DIAGONAL (0.908), by how narrow it is squashed. Added after the first control had failed."""
import sys, io, contextlib, re
src = open("analysis/piecat-list/tests.py").read(); s = src[src.index('def ratio'):src.index('for s in (0, .01):')]
import numpy as np
from scipy.spatial import ConvexHull
rng = np.random.default_rng(2); exec(s); m = flat(M[0]); m = m[rng.choice(len(m), 20000, False)]
sd = flat(D[rng.choice(len(D), 20000)]).std(0); print("spread of DIAGONAL in its broadest plane, levels:", np.round(sd, 1))
for k in (1, 2, 4, 8, 16):
    r = []
    for _ in range(40):
        a, b = rng.uniform(0, np.pi, 2); T = lambda t: np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]); q = m / m.std(0) @ T(a) * np.array([sd[0], sd[0] / k]) @ T(b); r.append(ratio(q + rng.normal(size=q.shape) * 1.5))
    print(f"narrowed {k:2} times: lowest ratio {min(r):.3f}, middle {np.median(r):.3f}")
