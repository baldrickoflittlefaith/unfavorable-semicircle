"Change 8: do even and odd rows hold the same thing at the same place?   PY -B analysis/moved-rows/parity.py > .../parity.txt"
import sys; sys.path.insert(0, "analysis/moved-rows")
from engine import *; from pictures import load
from scipy.ndimage import gaussian_filter as gf
G = np.fromfile("viewer/composites/one-offs/golden.rgb", np.uint8)[:769 * 769 * 3].reshape(769, 769, 3); br = (G.max(2) >= 200).astype(float); y, x = np.mgrid[:769, :769]
M = {"E, even rows": y % 2 == 0, "B, odd rows, even columns": (y % 2 == 1) & (x % 2 == 0), "C, odd rows, odd columns": (y % 2 == 1) & (x % 2 == 1), "E even columns": (y % 2 == 0) & (x % 2 == 0), "E odd columns": (y % 2 == 0) & (x % 2 == 1), "rows 0, 4, 8": y % 4 == 0, "rows 2, 6, 10": y % 4 == 2}
def dens(m, r0, r1, s=(4, 6)): m = m[r0:r1].astype(float); return gf(br[r0:r1] * m, s, mode="constant") / np.maximum(gf(m, s, mode="constant"), 1e-3)
def cor(u, v): return float(np.corrcoef(u.ravel(), v.ravel())[0, 1])
D = {k: dens(m, 676, 769) for k, m in M.items()}
for a, b in (("E, even rows", "B, odd rows, even columns"), ("E, even rows", "C, odd rows, odd columns"), ("B, odd rows, even columns", "C, odd rows, odd columns"), ("E even columns", "E odd columns"), ("rows 0, 4, 8", "rows 2, 6, 10")):
    print(f"strip | {a} against {b}: whole {cor(D[a], D[b]):.2f}; columns", ", ".join(f"{c}-{c+127}: {cor(D[a][:, c:c+128], D[b][:, c:c+128]):.2f}" for c in range(0, 768, 128)), flush=True)
for b in ("B, odd rows, even columns", "C, odd rows, odd columns", "E odd columns"):
    a = "E, even rows" if b[0] != "E" else "E even columns"
    for c in range(0, 640, 64):
        v = {s: cor(D[a][:, c:c + 128], D[b][:, c + s:c + s + 128]) for s in range(-60, 61) if c + s >= 0 and c + s + 128 <= 769}; o = sorted(v, key=v.get)[::-1]; pk = [s for s in o if all(v.get(s + e, -1) <= v[s] for e in (-1, 1))][:3]; print(f"strip | {a} at columns {c}-{c+127} found in {b}: at +0 {v[0]:.2f}; peaks", ", ".join(f"{s:+d}: {v[s]:.2f}" for s in pk))
print("ALL PICTURES")
for n, a in load().items():
    for side in ("rows", "columns"):
        q = a if side == "rows" else a.transpose(1, 0, 2); q = q[:400]; z, m = prepare(q); R, W = m.shape
        if W < 60 or R < 30: continue
        S = min(60, W // 4); p = parts(W, np.random.default_rng(1)); r = np.arange(R); g1 = g0 = 0; C = []; J0 = []; J1 = []
        for i in range(4):
            A = Side(z, m, (p != i).astype(np.float32), 4., 1.5, S); B = Side(z, m, (p == i).astype(np.float32), 4., 1.5, S, False, p * 0 + 1); b0 = b1 = None
            for sl in np.arange(-2, 2.1, .5):
                for c in range(-S, S + 1, 1 if R * W < 1e5 else 2):
                    d = np.round(sl * (r - R // 2)).astype(int) + c * (r % 2); l = like(A.judge(d))
                    if b1 is None or l > b1[0]: b1 = (l, c, d)
                    if c == 0 and (b0 is None or l > b0[0]): b0 = (l, 0, d)
            C.append(b1[1]); j0, j1 = B.judge(b0[2]), B.judge(b1[2]); g0 = g0 + gain(j0); g1 = g1 + gain(j1); J0.append(j0); J1.append(j1)
        zz = zed(g1, g0, R); print(f"{n}, {side}: offsets {C}, likeness {like(np.concatenate(J0)):.3f} -> {like(np.concatenate(J1)):.3f}, z {zz:.1f}", "MOVED AS A GROUP" if zz >= 5 and abs(np.median(C)) >= 3 else "", flush=True)
