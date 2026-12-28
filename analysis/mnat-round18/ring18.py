"""ring18.py: test B1. Do the edges in GOLDEN's bottom left panel run to, or round, one centre? Marks in CHECKS.txt.   python -B ring18.py > ring18.txt"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, numpy as np, pathlib, glob
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.fft import fft2, ifft2
P = pathlib.Path(__file__).resolve().parents[2]; rng = np.random.default_rng(18); T = 48; OUT = 100
G = np.fromfile(P / "viewer/composites/one-offs/golden.rgb", np.uint8).reshape(769, 769, 3)[386:674, 0:384].astype(float)   # 288 x 384
H, W = G.shape[:2]
def field(a, s):
    g = gaussian_filter(a.mean(2) if a.ndim == 3 else a, s); gy, gx = np.gradient(g); z = (gx + 1j * gy); m = np.abs(z); w = np.minimum(m, np.quantile(m, .98)); z = w * np.exp(4j * np.angle(z)); b = int(2 * s); z[:b] = 0; z[-b:] = 0; z[:, :b] = 0; z[:, -b:] = 0; return z / (np.abs(z).sum() + 1e-9)
sh = (H + 2 * OUT + H, W + 2 * OUT + W); yy = np.arange(-(H + OUT), H + OUT); xx = np.arange(-(W + OUT), W + OUT)
K = np.exp(-4j * np.arctan2(yy[:, None], xx[None])); SZ = (sh[0] + H, sh[1] + W); FK = fft2(K[::-1, ::-1], SZ)
def best(z):
    """highest agreement over all centres; +1: every edge points to the centre or runs round it"""
    # sum over x of z(x) K(x - c), for c from -OUT to H + OUT: a correlation
    c = np.real(ifft2(fft2(z, SZ) * FK)); r = c[OUT + H - 1 - OUT:OUT + H - 1 + H + OUT, OUT + W - 1 - OUT:OUT + W - 1 + W + OUT][::8, ::8]; i = np.unravel_index(int(r.argmax()), r.shape); return float(r[i]), (i[0] * 8 - OUT, i[1] * 8 - OUT)
def shuffled(z):
    b = [z[i:i + T, j:j + T] for i in range(0, H, T) for j in range(0, W, T)]; o = rng.permutation(len(b)); n = W // T; return np.concatenate([np.concatenate([b[k] for k in o[r * n:(r + 1) * n]], 1) for r in range(H // T)])
def judge(a, n):
    r = []
    for s in (2, 4, 6):
        z = field(a, s); v, c = best(z); L = np.sort([best(shuffled(z))[0] for _ in range(n)]); r.append((s, v, c, float(L[int(.95 * n)]), float(L[-1]), int((L >= v).sum())))
    return r
def photos():
    import sklearn.datasets as d, matplotlib.cbook as cb
    o = [np.asarray(Image.fromarray(z)).astype(float) for z in d.load_sample_images().images] + [np.asarray(Image.open(cb.get_sample_data("grace_hopper.jpg")).convert("RGB")).astype(float)]
    for n in ("Hand_With_Reflecting_Sphere.jpg",): o.append(np.asarray(Image.open(P / "sources/community-wiki/docs" / n).convert("RGB")).astype(float))
    return o
def piece(o):
    a = o[rng.integers(len(o))]; k = rng.uniform(.45, .95) * min(a.shape[0] / H, a.shape[1] / W); h, w = int(H * k), int(W * k); y, x = rng.integers(0, a.shape[0] - h + 1), rng.integers(0, a.shape[1] - w + 1); q = np.asarray(Image.fromarray(a[y:y + h, x:x + w].astype(np.uint8)).resize((W, H))).astype(float); return q[:, ::-1] if rng.random() < .5 else q
def bent(q):
    cy, cx = rng.uniform(H * .3, H * .7), rng.uniform(W * .3, W * .7); y, x = np.mgrid[:H, :W]; r = np.hypot(y - cy, x - cx); t = np.arctan2(y - cy, x - cx); return np.stack([map_coordinates(q[..., c], [np.clip(r / r.max() * (H - 1), 0, H - 1), (t + np.pi) / 2 / np.pi * (W - 1)], order=1) for c in range(3)], 2), (int(cy), int(cx))
def dotted(q):
    """random dots, each channel on or off, 11% of the places lit"""
    q = q / q.max(); u = rng.random((H, W))[..., None]; lo, hi = 0, 4
    for _ in range(30):
        m = (lo + hi) / 2; f = (u < q ** 1.5 * m).any(2).mean(); lo, hi = (m, hi) if f < .11 else (lo, m)
    return (u < q ** 1.5 * lo) * 255.
if __name__ == "__main__" and sys.argv[1:] != ["control"]:
    print("GOLDEN, bottom left panel, %d x %d, %.1f%% lit" % (H, W, 100 * (G.max(2) > 60).mean()))
    for s, v, c, l, m, n in judge(G, 200): print("  blur %d: agreement %.3f, best centre row %d, column %d of the panel; shuffled squares: 95%% line %.3f, highest %.3f, as high in %d of 200" % (s, v, *c, l, m, n), flush=True)
if __name__ == "__main__" and sys.argv[1:] == ["control"]:
    o = photos(); R = {"bent": [], "not bent": []}; near = 0
    for i in range(40):
        q = piece(o); b, c = bent(q)
        for k, a in (("bent", b), ("not bent", q)):
            j = judge(dotted(a), 19); R[k].append([z[5] == 0 for z in j])
            if k == "bent": near += any(np.hypot(z[2][0] - c[0], z[2][1] - c[1]) < 24 for z in j)
    for k, v in R.items(): v = np.array(v); print("control, %s pictures over their own 95%% line: blur 2: %d, blur 4: %d, blur 6: %d; in at least two of the three: %d of 40" % (k, *v.sum(0), (v.sum(1) >= 2).sum()))
    print("bent pictures whose centre was found to within 24 pixels at one of the blurs: %d of 40" % near)
