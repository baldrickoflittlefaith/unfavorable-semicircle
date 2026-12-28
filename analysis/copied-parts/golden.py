"""GOLDEN's top left panel, first picture: the faint move (20, 32), looked at   -> golden.txt, golden-place.png"""
import os, sys; os.environ["CUDA_VISIBLE_DEVICES"] = ""; sys.path[:0] = ["analysis/copied-parts"]
from lib import *; from pics import load
from PIL import Image
f, ok, d = load()["GOLDEN top left, first"]; w = ok.astype(np.float32); x = (f > 30).astype(np.float32); z = (x - smooth(x, w, 4)) * w; z -= z.sum() / w.sum() * w; W = (slice(0, 150), slice(40, 240))
def h(i, j, A=W):
    a, k = z[A], w[A]; r, c = A[0].start + i, A[1].start + j
    b, l = z[r:r + a.shape[0], c:c + a.shape[1]], w[r:r + a.shape[0], c:c + a.shape[1]]; m = (k[:b.shape[0], :b.shape[1]] > 0) & (l > 0); a = a[:b.shape[0], :b.shape[1]]; return float(np.corrcoef(a[m], b[m])[0, 1]), int(m.sum())
R = sorted(((round(h(i, j)[0], 3), i, j) for i in range(0, 200) for j in range(-40, 140) if max(i, abs(j)) > 4), reverse=True); out = open(OUT + "golden.txt", "w")
print("rows 0 to 149, columns 40 to 239 against the same moved: best (likeness, rows, columns)", R[:14], "median", np.median([r[0] for r in R]), file=out); print(open(OUT + "golden.txt").read())
p = x[0:150, 40:240]; q = x[20:170, 72:272]; g = lambda u: np.kron(u, np.ones((4, 4, 1))) * 255; s = np.stack([p, p, p], -1); t = np.stack([q, q, q], -1); Image.fromarray(np.concatenate([g(s), g(t), g(np.stack([p, q, q], -1))], 1).astype(np.uint8)).save(OUT + "golden-place.png")
