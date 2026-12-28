"""Planted lists. PYTHON -B analysis/harvest-list/plant.py WORK PART : PART 0 or 1, writes WORK/plantedPART.npz (not kept in the project)"""
import sys; sys.path.insert(0, "analysis/harvest-list")
import numpy as np, core as C, sim
part = int(sys.argv[2]); rng = np.random.default_rng(20261226 + part); out = {}; info = []
UP = np.array([0, 0]); SIX = np.array([(0, 0), (0, 1), (1, 1), (1, 1), (1, 0), (0, 0)]) - .5            # the six corners of a square
def cut(L, D, r0, rows, vary=0):
    s = np.cumsum(np.r_[0, D + (6 * rng.integers(-(vary // 6), vary // 6 + 1, rows - 1) if vary else np.zeros(rows - 1, int))]); i = r0 + s[:, None] + np.arange(700); q, k = np.divmod(i, 6); q = q.clip(0, len(L) - 1); return L[q] + SIX[k]
def irregular():
    while True:
        a = np.linspace(0, 2 * np.pi, 720, endpoint=False); k = rng.integers(3, 7); m = np.zeros(720)
        for c in rng.uniform(0, 2 * np.pi, k): d = np.abs((a - c + np.pi) % (2 * np.pi) - np.pi); m = np.maximum(m, rng.uniform(.1, .25) * np.exp(-(d / rng.uniform(.15, .4)) ** 2))
        X, Z = C.PY - 136., C.PZ - 136.; u = np.arctan2(Z, X) % (2 * np.pi); rad = 114 / np.maximum(np.abs(np.cos(u)), np.abs(np.sin(u))); r = np.hypot(X, Z); keep = (C.PY > 22) & (C.PZ > 22) & (r < np.minimum(rad, 150) * (1 - m[(u / (2 * np.pi) * 720).astype(int) % 720])); return C.FULL[keep]
jobs = ["slab"] * 20 + ["outline"] * 10 + ["varied"] * 10
for i, kind in list(enumerate(jobs))[part::2]:
    while True:                                                        # the sheet must hold 45 rows with a step in the range searched
        b = [int(v) for v in np.r_[rng.integers(23, 31, 2), rng.integers(230, 251, 2)]]; b = [b[0], b[2], b[1], b[3]]; t = int(rng.integers(0, 4)); L = irregular() if kind == "outline" else C.build(C.PY, C.PZ, C.PR, C.WR, *b, t)
        n = int(rng.integers(len(L) // 46, (len(L) - 150) // 45 + 1)); D = 6 * n + 1
        if n > 990: break
    # the lower sheet fills rows 0 to 44; the upper one is the same sheet begun again at its own start in row 46
    g = [C.O0[0] + rng.uniform(-1, 1), C.O0[1] + rng.uniform(-1, 1), 138 + rng.uniform(-3, 3)]; a = int(rng.integers(0, 40)) * 6; v = 60 if kind == "varied" else 0
    P = np.concatenate([cut(L, D, a, 46, v), cut(L, D, 6 * int(rng.integers(0, 600)) + 46 % 6, 24, v)]) * g[2] / 256 + np.array(g[:2]); h = np.where(np.arange(70) < 45, 9.2, 11.3)
    x, same, _ = sim.video(np.concatenate([P, np.broadcast_to(h[:, None, None], (70, 700, 1))], 2), C.W, 16, "plant%d" % part); out["x%d" % i] = x.astype(np.uint8); info.append((i, kind, n, len(L), *(b if kind != "outline" else [0] * 4), t, *g, a // 6)); print(*info[-1], "row pixels off by %.2f" % np.mean((x[:45, :, :2] - P[:45]) ** 2), flush=True)
np.savez_compressed(C.W + "/planted%d.npz" % part, info=np.array(info, object).astype(str), **out)
