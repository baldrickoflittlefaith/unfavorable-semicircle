"""P6, P7.   nice PYTHON -B analysis/blender-steps/point_miss.py WORK > analysis/blender-steps/point_miss.txt"""
import sys; sys.path[:0] = ["analysis/blender-steps", "analysis/remesh-order"]; from point_grid import *; from scipy.spatial import cKDTree
S = sys.argv[1]; r = np.random.default_rng(6); G = np.load(S + "/pointgrid.npz"); T = rule.rule("remesh", 6); L = float(G["L6"]); bx = L / 64; g = np.stack(np.meshgrid(*[np.arange(65.)] * 3, indexing="ij"), -1)
def surface(q, mid, k=8):
    """q: places in boxes. Distance from mid by direction = mean of the k nearest directions -> faces of the closed surface (middles), and how far the nearest place in direction is (degrees)"""
    d = q - mid; R = np.linalg.norm(d, axis=1); t = cKDTree(d / R[:, None]); x = (g - mid).reshape(-1, 3); X = np.linalg.norm(x, axis=1); a, i = t.query(x / np.maximum(X, 1e-9)[:, None], k); inside = (X < R[i].mean(1)).reshape(65, 65, 65); F = []
    for ax in range(3): A = [slice(0, 64)] * 3; B = list(A); B[ax] = slice(1, 65); w = np.argwhere(inside[tuple(A)] != inside[tuple(B)]); F.append(w + .5 * np.eye(3)[ax])
    F = np.concatenate(F); y = F - mid; return F, np.degrees(2 * np.arcsin(t.query(y / np.linalg.norm(y, axis=1)[:, None])[0] / 2))
def one(nm, q, mid, n):
    """n: direction of the sent side"""
    F, gap = surface(q, mid); h, H = (q - mid) @ n, (F - mid) @ n; near = gap < 6; print(f"{nm}: places {len(q)}, faces of the surface near them {near.sum()}, ratio {len(q) / near.sum():.3f}; by height over the plane through the middle (boxes), places / faces:", [(int(a), int(((h >= a) & (h < a + 4)).sum()), int(((H >= a) & (H < a + 4)).sum())) for a in range(-12, 28, 4)], flush=True)
def place(q, nm): e, v = rule.chain(q, T, 1., 0, 0); print(f"   {nm}: placed within one box {v / len(q):.4f}")
q = put(G["R6"], G["c6"], L, 6); fitc = lambda q: np.linalg.lstsq(np.c_[2 * q, np.ones(len(q))], (q ** 2).sum(1), rcond=None)[0][:3]; mid = fitc(q); nb_ = q.mean(0) - mid; nb_ /= np.linalg.norm(nb_); print("ball's middle in boxes from the cube's middle", (mid - 32).round(1), "sent side in colours", (G["R6"] @ nb_).round(2)); place(q, "POINT")
Z = np.load(S + "/ball.npz"); b = Z["q"]; m0 = fitc(b); keep = (b - m0) @ nb_ > 0; sig = 3 / np.sqrt(3) / bx; print("control: 2.79b's faces", len(b), "on the kept side", keep.sum())
one("POINT", q, mid, nb_)
for nm, k in (("control, complete", keep), ("control, 10% taken", keep & ~Z["sel10"]), ("control, 50% taken", keep & ~Z["sel50"])):
    for s in (sig, 3 / bx): x = b[k] + r.normal(0, s, (k.sum(), 3)); place(x, f"{nm}, noise {s * bx:.1f} levels a direction")
    one(nm, b[k] + r.normal(0, sig, (k.sum(), 3)), m0, nb_)
