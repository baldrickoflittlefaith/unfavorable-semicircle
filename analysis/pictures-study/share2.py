"""Second, stricter comparison: whitened correlation, scored as peak height over the spread of the same correlation surface.
Whitening makes every spatial frequency count equally, so broad light/dark areas cannot match by accident.
Usage: share2.py GALLERY.npz OUT.tsv MODE   MODE native (same pixel size, and 2:1) or scales (all reduced to 128 px, 25 scale steps)"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *
SKIP = {"DDRDONE", "REVI", "A574016", "CAB", "MUL", "EL", "DIFF", "QUOT", "COEF", "RELOCK", "FMI", "UNNAMED"}
mode = sys.argv[3]; N = 1024 if mode == "native" else 256
g = np.load(sys.argv[1]); names = [n for n in g.files if n not in SKIP]


def resize(a, w, h): return np.asarray(Image.fromarray(a).resize((max(4, w), max(4, h)), Image.BOX if w < a.shape[1] else Image.BILINEAR))


def feat(im, kind):
    im = im.astype(np.float32); y = im.mean(-1)
    if kind == "lum": return np.minimum(y, np.percentile(y, 90) + 20)
    e = np.zeros_like(y); e[:, 1:] += np.abs(np.diff(y, axis=1)); e[1:] += np.abs(np.diff(y, axis=0)); return np.sqrt(e)


def white(a):
    """Zero mean, soft edges, flat spectrum up to a smooth roll-off."""
    a = a - a.mean(); h, w = a.shape; wy = np.minimum(1, np.minimum(np.arange(h) + 1, h - np.arange(h)) / max(2, h * .06)); wx = np.minimum(1, np.minimum(np.arange(w) + 1, w - np.arange(w)) / max(2, w * .06))
    f = np.fft.rfft2(a * wy[:, None] * wx, (N, N)); m = np.abs(f)
    s = np.sqrt(np.fft.irfft2(np.fft.rfft2(m ** 2) * KS, m.shape)); return f / np.maximum(s, 1e-3 * s.max()) * ROLL


fy, fx = np.fft.fftfreq(N)[:, None], np.fft.rfftfreq(N)[None]; rr = np.hypot(fy, fx); ROLL = np.exp(-(rr / (.18 if mode == "native" else .25)) ** 2) * (rr > .01)
_k = np.zeros((N, N // 2 + 1)); _yy = np.minimum(np.arange(N), N - np.arange(N))[:, None]; _xx = np.minimum(np.arange(N // 2 + 1), N // 2 + 1 - np.arange(N // 2 + 1))[None]
_k = np.exp(-(_yy ** 2 + _xx ** 2) / (2 * 6 ** 2)); KS = np.fft.rfft2(_k / _k.sum()).real


_lag = {}


def overlap(a, b):
    """Shared area at every lag, for rectangles a and b (heights, widths)."""
    def one(p, q):
        if (p, q) not in _lag:
            d = np.arange(N); d = np.where(d > N // 2, d - N, d)  # template start inside the picture
            _lag[p, q] = np.clip(np.minimum(q, d + p) - np.maximum(0, d), 0, None).astype(np.float32)
        return _lag[p, q]
    return one(a[0], b[0])[:, None] * one(a[1], b[1])[None]


def orient(a):
    for k in range(4):
        r = np.rot90(a, k); yield f"{k*90}", r; yield f"{k*90}m", r[:, ::-1]


res = {}; t0 = time.time(); tried = looked = 0
for kind in ("lum", "edge"):
    base = {}
    for n in names:
        a = feat(g[n], kind); s = min(1, 512 / max(a.shape)) if mode == "native" else 128 / max(a.shape)
        base[n] = a if (mode == "native" and max(a.shape) <= 512) else a[:512, :512] if mode == "native" else resize(a, round(a.shape[1] * s), round(a.shape[0] * s))
    B = {n: white(base[n]).conj().astype(np.complex64) for n in names}
    steps = (1, .5, 2) if mode == "native" else [.25 * 1.0595 ** k for k in range(25)]
    for i, n in enumerate(names):
        for st in steps:
            a = feat(g[n], kind); ww = round(base[n].shape[1] * st); hh = round(base[n].shape[0] * st)
            if min(ww, hh) < 24 or max(ww, hh) > N // 2: continue
            t = resize(base[n], ww, hh) if st != 1 else base[n]
            for o, r in orient(t):
                f = white(r)
                for m in names:
                    if m == n or (st == 1 and m < n): continue
                    c = np.fft.irfft2(f.conj() * B[m].conj(), (N, N)); sh = base[m].shape; ov = overlap(r.shape, sh); ok = ov >= .5 * min(r.size, base[m].size); tried += 1
                    c = np.where(ok, c / np.sqrt(np.maximum(ov, 1)), 0); sd = np.sqrt((c ** 2).sum() / max(1, ok.sum())); p = np.abs(c); j = p.argmax(); z = p.flat[j] / sd; looked += int(ok.sum())
                    if not np.isfinite(z) or sd == 0: continue
                    k = tuple(sorted((n, m)))
                    if k not in res or z > res[k][0]: res[k] = (z, n, m, kind, round(st, 3), o, "neg" if c.flat[j] < 0 else "pos", *[int(v - N if v > N // 2 else v) for v in np.unravel_index(j, c.shape)])
        print(kind, n, round(time.time() - t0), flush=True)
v = sorted(res.values(), reverse=True); z = np.array([r[0] for r in v]); cells = looked * (.03 if mode == 'native' else .06)
with open(sys.argv[2], "w") as f:
    print(f"# {len(v)} pairs, {tried} correlation maps; pair best: median {np.median(z):.2f}, 95% {np.percentile(z,95):.2f}; Gaussian chance level for the best of all {np.sqrt(2*np.log(cells)):.2f}", file=f)
    for r in v: print("%.2f\t" % r[0] + "\t".join(map(str, r[1:])), file=f)
