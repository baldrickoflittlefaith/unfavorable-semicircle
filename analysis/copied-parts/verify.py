"""Step 5, last part: one move laid over the whole picture.   PY -B analysis/copied-parts/verify.py NAME mirrored angle move_row move_column [SOURCE]   -> verify.txt, NAME-....png
Share of places whose surroundings (Gaussian of 6 pixels) are alike by more than 0.6 at this move, against 60 random moves in the same position."""
import sys; sys.path[:0] = ["analysis/copied-parts"]
from lib import *; from pics import load
from scipy.ndimage import map_coordinates, label
from PIL import Image
P = load(); n, m, a = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); t = np.array([float(v) for v in sys.argv[4:6]]); src = sys.argv[6] if len(sys.argv) > 6 else n
f, ok, d = P[n]; T = feature(f, ok, d); S = feature(*P[src]); h, w = T.shape; y, x = np.mgrid[:h, :w]; g = lambda z: gaussian_filter(z, 6, mode="wrap"); M = np.linalg.inv(matrix(m, a)); eT = g(T * T) - g(T)**2; floor = np.median(eT) / 16; lit = g(((f > 30) & ok).astype(float)) > .02
def alike(t):
    q = np.stack([y - t[0], x - t[1]], -1) @ M.T; A = map_coordinates(S, [q[..., 0], q[..., 1]], order=1, mode="grid-wrap"); return (g(A * T) - g(A) * g(T)) / np.sqrt(np.maximum(g(A * A) - g(A)**2, floor) * np.maximum(eT, floor))
K = [(0, 0)] if src == n else [(i * h, j * w) for i in range(-int(np.ceil(max(S.shape) / h)) - 1, int(np.ceil(max(S.shape) / h)) + 2) for j in range(-int(np.ceil(max(S.shape) / w)) - 1, int(np.ceil(max(S.shape) / w)) + 2)]      # another picture may be larger: the same move, whole target sizes further
def inside(t): q = np.stack([y - t[0], x - t[1]], -1) @ M.T; return ((q >= 0) & (q <= np.array(S.shape) - 1)).all(2)
def share(t): return (alike(t) > .6)[lit].mean() if src == n else ((alike(t) > .6) & inside(t))[lit].mean() if inside(t).any() else 0
k0 = max(K, key=lambda k: share(t + k)); t = t + k0; best = max((share(t + (i, j)), i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)); t = t + best[1:]; L = alike(t) * (1 if src == n else inside(t)); rng = np.random.default_rng(4); other = []
while len(other) < 60:
    u = rng.uniform(0, (h, w))
    if a or m or np.minimum(u, np.array([h, w]) - u).max() > 24: other.append(max(share(u + k) for k in K))
lab, k = label((L > .6) & lit); big = np.bincount(lab.ravel())[1:].max(initial=0)
s = f"{n}{' from ' + src if src != n else ''}, {'mirrored, ' if m else ''}turned {a}, move {t}: alike {best[0]:.4f} of the lit places, at 60 random moves at most {max(other):.4f}; largest connected area {big} pixels"; print(s); print(s, file=open(OUT + "verify.txt", "a"))
q = np.clip(f if d else (f - f.min()) / np.ptp(f) * 255, 0, 255); I = np.stack([q, q, q], -1); e = (L > .6) & lit; I[..., 0] = np.where(e, 255 * .4 + .6 * q, q); z = max(1, 900 // max(h, w)); Image.fromarray(np.clip(np.concatenate([np.stack([q] * 3, -1), I], 1), 0, 255).astype(np.uint8)).resize((2 * w * z, h * z), 0).save(OUT + "_".join((n + "-" + "-".join(sys.argv[2:6]) + ("-from-" + src if src != n else "")).replace(",", "").split()) + ".png")
