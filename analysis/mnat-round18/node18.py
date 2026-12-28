"""node18.py: test B4. Do the parts of NODE's picture stand in a regular grid? Marks in CHECKS.txt.   python -B node18.py > node18.txt"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np, pathlib
from PIL import Image
from scipy.ndimage import uniform_filter1d, median_filter
P = pathlib.Path(__file__).resolve().parents[2]; A = np.asarray(Image.open(P / "analysis/widths-and-delock/pictures/node-699.png").convert("RGB")).astype(float); rng = np.random.default_rng(18)
def edges(a):
    """strength of an edge between columns c-1 and c, evened by a running middle value"""
    s = uniform_filter1d(a, 9, axis=0); W = a.shape[1]; e = np.zeros(W)
    for c in range(3, W - 3): e[c] = np.abs(s[:, c:c + 3].mean(1) - s[:, c - 3:c].mean(1)).mean()
    e[:3] = e[3]; e[W - 3:] = e[W - 4]; m = median_filter(e, 31, mode="nearest"); z = e - m; return np.clip(z / (1.4826 * np.median(np.abs(z)) + 1e-9), -3, 8)
def score(z):
    W = len(z); best = (-9, 0, 0, 0); q = np.maximum(z, np.maximum(np.roll(z, 1), np.roll(z, -1)))
    for p in np.arange(20, W / 3 + .1, .5):
        k = np.arange(0, int(W / p) + 1); o = np.arange(0, int(np.ceil(p))); X = np.round(o[:, None] + k * p).astype(int); ok = X < W; X[~ok] = 0
        for g in range(0, 17):
            if g > p - 12: break
            Y = X + g; oy = ok & (Y < W); Y = np.where(oy, Y, 0); v = (q[X] * ok).sum(1) + (0 if g == 0 else (q[Y] * oy).sum(1)); n = ok.sum(1) + (0 if g == 0 else oy.sum(1)); s = v / np.sqrt(n); i = int(s.argmax())
            if s[i] > best[0]: best = (float(s[i]), float(p), int(o[i]), g)
    return best
def turned(z):
    n = len(z) // 4; return np.concatenate([np.roll(z[i * n:(i + 1) * n if i < 3 else None], rng.integers(n)) for i in range(4)])
def limit(z, n): v = np.sort([score(turned(z))[0] for _ in range(n)]); return float(v[int(.95 * n)]), v
def planted(gap, frac=False):
    H, W = A.shape[:2]; b = A.copy(); p = rng.uniform(40, 200) if frac else int(rng.integers(40, 200)); q = int(rng.integers(30, 99)); g = int(rng.integers(2, 17)) if gap else 0; ox, oy = rng.integers(0, int(p)), rng.integers(0, q)
    for r in range(-1, H // q + 1):
        for c in range(-1, int(W / p) + 1):
            if rng.random() < .5: continue
            y0, x0 = oy + r * q, int(round(ox + c * p)); h, w = q - g, int(round(p)) - g; sy, sx = rng.integers(0, H - h), rng.integers(0, W - w); t = A[sy:sy + h, sx:sx + w]
            if rng.random() < .5: t = t[:, ::-1]
            ys, xs = max(0, y0), max(0, x0); ye, xe = min(H, y0 + h), min(W, x0 + w)
            if ye > ys and xe > xs: b[ys:ye, xs:xe] = t[ys - y0:ye - y0, xs - x0:xe - x0]
    return b, (p, q, g)
if __name__ == "__main__":
    print("NODE", A.shape); L = {}
    for n, a in (("columns", A), ("rows", A.transpose(1, 0, 2))):
        z = edges(a); s = score(z); l, v = limit(z, 1000); L[n] = l; print("%s: best %.2f at spacing %.1f, start %d, gap %d; 95%% line of 1,000 turned rows %.2f; as high or higher in %d of 1,000 -> %s" % (n, *s, l, (v >= s[0]).sum(), "over" if s[0] > l else "under"), flush=True); print("   strongest single edges:", ", ".join("%d (%.1f)" % (i, z[i]) for i in np.argsort(-z)[:8]))
    for gap in (False, True):
        c = r = both = 0
        for i in range(40):
            b, t = planted(gap); sc = score(edges(b)); sr = score(edges(b.transpose(1, 0, 2))); lc, _ = limit(edges(b), 40); lr, _ = limit(edges(b.transpose(1, 0, 2)), 40); c += sc[0] > lc; r += sr[0] > lr; both += sc[0] > lc or sr[0] > lr
        print("planted grids %s: over their own 95%% line in columns %d, in rows %d, in at least one %d of 40" % ("with gaps" if gap else "without gaps", c, r, both), flush=True)
