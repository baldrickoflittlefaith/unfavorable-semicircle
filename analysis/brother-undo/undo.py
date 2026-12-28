"""Shared by plant.py and brother.py: the pairs, the network that undoes the change, the families of changes, the video."""
import os; os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
N = 512; Y, X = np.mgrid[:N, :N] - 255.5; FAR = abs(Y) + abs(X); IN = FAR <= 150; PAIRS = FAR <= 140
CLEAR = PAIRS & (abs(Y) > 3) & (abs(X) > 3); ONE = CLEAR & (Y * X > 0); TWO = CLEAR & (Y * X < 0)
state = lambda a: np.digitize(a, (31, 95, 172))


def patches(new, reg, r):
    p = np.pad(np.where(IN, new, 0) if r else new, r); y, x = np.nonzero(reg)
    return np.stack([p[y + a, x + b] for a in range(2 * r + 1) for b in range(2 * r + 1)], 1).astype(np.float32) / 128


class Net:
    """One hidden layer, learned with Adam. states: four chances; otherwise one brightness (least squares)."""
    def __init__(s, x, t, seed=0, hidden=64, rounds=100, batch=128, rate=3e-3, decay=1e-4, states=True):
        r = np.random.default_rng(seed); k = 4 if states else 1; s.m, s.states = x.mean(0), states; x = x - s.m; f = np.float32
        s.w = [(r.standard_normal((x.shape[1], hidden)) / x.shape[1] ** .5 * 1.4).astype(f), r.uniform(-.5, .5, hidden).astype(f), (r.standard_normal((hidden, k)) * .05).astype(f), np.zeros(k, f)]
        T = np.eye(4, dtype=f)[t] if states else (np.asarray(t, f)[:, None] / 128); m = [0 * w for w in s.w]; v = [0 * w for w in s.w]; n = 0; total = rounds * (len(x) // batch)
        for _ in range(rounds):
            o = r.permutation(len(x))
            for i in range(len(x) // batch):
                j = o[i * batch:(i + 1) * batch]; a, z, y = s.run(x[j]); d = (y - T[j]) / batch * (1 if states else 2); b = (d @ s.w[2].T) * (z > 0); g = [a.T @ b, b.sum(0), z.T @ d, d.sum(0)]; n += 1; q = rate * (1 - n / total) + 1e-5
                for l in range(4):
                    if l in (0, 2): g[l] = g[l] + decay * s.w[l]
                    m[l] = .9 * m[l] + .1 * g[l]; v[l] = .999 * v[l] + .001 * g[l] ** 2; s.w[l] = s.w[l] - q * (m[l] / (1 - .9 ** n)) / (np.sqrt(v[l] / (1 - .999 ** n)) + 1e-8)
    def run(s, x):
        z = np.maximum(x @ s.w[0] + s.w[1], 0); y = z @ s.w[2] + s.w[3]
        if s.states: y = np.exp(y - y.max(1, keepdims=True)); y /= y.sum(1, keepdims=True)
        return x, z, y
    def __call__(s, x): return s.run(x - s.m)[2]


def called(p, limit): return np.where(1 - p[:, 0] >= limit, p[:, 1:].argmax(1) + 1, 0)


def undo(new, old, learn, hidden, r=2, seed=0, part=1.):
    """learned on one region, applied to the other. Returns the called states, the chances, the true states"""
    x, t = patches(new, learn, r), state(old[learn]); g = np.random.default_rng(seed + 50)
    if part < 1: j = g.permutation(len(x))[:int(part * len(x))]; x, t = x[j], t[j]
    net = Net(x, t, seed); tiny = lambda p: p + np.array([[1, 0, 0, 0]]) * g.uniform(0, 1e-6, (len(p), 1))   # equal chances are parted by lot
    lit = np.sort(1 - tiny(net(x))[:, 0])[::-1]; k = int((t > 0).sum()); p = tiny(net(patches(new, hidden, r)))
    return called(p, lit[min(k, len(lit) - 1)]), p, state(old[hidden])


def right(c, t): return float((c == t)[t > 0].mean())
def both(new, old, r=2, part=1., reg=(ONE, TWO)): return [undo(new, old, a, b, r, part=part) for a, b in (reg, reg[::-1])]
def lit_right(res): return float(np.mean([right(c, t) for c, _, t in res]))


# ---------- the change itself: families, each old -> new
def blur(o, w): return gaussian_filter(o, w)
def sharpen(o, w, a): return np.clip(o + a * (o - gaussian_filter(o, w)), 0, 255)
def resize(o, m, how): i = Image.fromarray(o.astype(np.float32)); return np.clip(np.asarray(i.resize((m, m), how).resize((N, N), how), float), 0, 255)
def families(sizes):
    yield "none", (), lambda o: o
    for w in np.arange(.3, 1.55, .05): yield "blur", (round(float(w), 2),), lambda o, w=w: blur(o, w)
    for w in (.5, .75, 1, 1.5, 2, 3):
        for a in (.25, .5, .75, 1, 1.5, 2, 3, 4): yield "sharpening", (w, a), lambda o, w=w, a=a: sharpen(o, w, a)
    for how in (Image.BILINEAR, Image.BICUBIC):
        for m in sizes(how): yield "resizing", (m, "bilinear" if how == Image.BILINEAR else "bicubic"), lambda o, m=m, how=how: resize(o, m, how)


def forward(new, old):
    """share of the spread of NEW left over in hidden pairs, best setting (chosen on learning pairs) of each family; likeness of neighboring leftovers of 'none'; the name.
    Sizes 256 to 511: every fourth first, then the six around the best of each way"""
    o = np.where(IN, old, 0).astype(float); turns = ((ONE, TWO), (TWO, ONE)); top = [{}, {}]; tried = {}
    def go(sizes, only=None):
        for kind, how, f in families(sizes):
            if only and kind != only: continue
            q = f(o)
            for k, (a, b) in enumerate(turns):
                u = q[a]; c, d = np.polyfit(u, new[a], 1); g = lambda z: np.clip(c * z + d, 0, 255); e = float(((g(u) - new[a]) ** 2).mean()); tried[(k, kind, how)] = e
                if kind not in top[k] or e < top[k][kind][0]: h = new[b] - g(q[b]); top[k][kind] = (e, float((h ** 2).mean() / new[b].var()), how, h)
    go(lambda how: range(256, 512, 4)); near_best = {}
    for how, n in ((Image.BILINEAR, "bilinear"), (Image.BICUBIC, "bicubic")): near_best[how] = sorted({m + j for k in (0, 1) for m in [min((e, h[0]) for (kk, kind, h), e in tried.items() if kk == k and kind == "resizing" and h[1] == n)[1]] for j in (-3, -2, -1, 1, 2, 3) if 256 <= m + j < 512})
    go(lambda how: near_best[how], "resizing")
    left = {kind: float(np.mean([top[k][kind][1] for k in (0, 1)])) for kind in top[0]}; best = {kind: [top[k][kind][2] for k in (0, 1)] for kind in top[0]}; rest = np.full((N, N), np.nan)
    for k in (0, 1): rest[turns[k][1]] = top[k]["none"][3]
    near = []
    for p, q in ((rest[1:], rest[:-1]), (rest[:, 1:], rest[:, :-1]), (rest[1:, 1:], rest[:-1, :-1]), (rest[1:, :-1], rest[:-1, 1:])): m = np.isfinite(p) & np.isfinite(q); near.append(np.corrcoef(p[m], q[m])[0, 1])
    near = float(np.mean(near)); w = min(("blur", "sharpening", "resizing"), key=left.get); name = w if left[w] < .5 * left["none"] else "noise" if near < .15 else "added layer"
    return name, left, best, near


def video(old, new, D):
    """the pixels of both squares, row by row, one a frame, through H.264 and VP8"""
    s = np.clip(np.round(np.concatenate([new[IN], old[IN]])), 0, 255).astype(np.uint8); a, b = f"{D}/a.mp4", f"{D}/b.webm"; V = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-threads", "1"]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "50x50", "-r", "30", "-i", "-", "-threads", "1", "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p", a], stdin=subprocess.PIPE)
    for i in range(0, len(s), 1000): p.stdin.write(np.broadcast_to(s[i:i + 1000, None, None], (len(s[i:i + 1000]), 50, 50)).tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(V + ["-i", a, "-c:v", "libvpx", "-threads", "1", "-deadline", "realtime", "-cpu-used", "4", "-b:v", "70k", "-crf", "10", b], check=True, stdin=subprocess.DEVNULL)
    q = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", b, "-fps_mode", "passthrough", "-vf", "crop=26:26:12:12,scale=1:1:flags=area", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout
    k = np.frombuffer(q, np.uint8).astype(float); assert len(k) == len(s), (len(k), len(s)); off = float((abs(k - s) > 5).mean()); n, o = np.zeros((N, N)), np.zeros((N, N)); m = int(IN.sum()); n[IN], o[IN] = k[:m], k[m:]; os.remove(a); os.remove(b)
    return o, n, off
