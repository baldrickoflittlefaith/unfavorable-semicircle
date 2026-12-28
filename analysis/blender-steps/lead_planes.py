"""Second check, written apart from the other scripts: do the LAST colours of POINT lie on three planes at right angles through one point, as the last squares of a Remesh list must?
For windows of 400 numbers, a free cross of three planes (any turn, any middle) is fitted to the first, third, fifth... 20 numbers and scored on the others: share within 3 levels of a plane. No use is made of Blender or of the other scripts' fit.
   python lead_planes.py"""
import numpy as np
from PIL import Image
from scipy.spatial.transform import Rotation as Ro
from scipy.optimize import minimize
T = np.asarray(Image.open("sources/community-wiki/docs/POINT_composite.full.png").convert("RGBA")).reshape(-1, 4)[:5819 * 44].reshape(-1, 44, 4)
P = np.median(T[(T[..., 3] > 0).mean(1) > .5][..., :3], 1).astype(float); print(len(P), "colours"); rng = np.random.default_rng(1); N = 400
def near(q, X): return np.abs((X - q[3:]) @ Ro.from_rotvec(q[:3]).as_matrix()).min(1)
def fit(X):
    h = (np.arange(len(X)) // 20) % 2 == 0; A, B = X[h], X[~h]; cost = lambda q: np.minimum(near(q, A), 9).mean(); m = X.mean(0); S = []
    for _ in range(4000): S.append(np.r_[Ro.random(random_state=rng).as_rotvec(), m + rng.uniform(-60, 60, 3)])
    S = sorted(S, key=cost)[:30]; q = min((minimize(cost, s, method="Nelder-Mead", options=dict(maxiter=1500, xatol=1e-3, fatol=1e-4)).x for s in S), key=cost)
    return (near(q, A) < 3).mean(), (near(q, B) < 3).mean(), q
for a in list(range(0, len(P) - N, 600)) + [len(P) - N]:
    f, t, q = fit(P[a:a + N]); R = Ro.from_rotvec(q[:3]).as_matrix(); print(f"numbers {a:4d} to {a + N:4d}: fitted {f:.2f}, others {t:.2f}   middle {q[3:].round(0)}   smallest turn from the colour axes {np.degrees(np.arccos(np.abs(R).max(0))).round(0)}")
