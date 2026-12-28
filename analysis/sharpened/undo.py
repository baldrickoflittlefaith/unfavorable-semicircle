"""B: does the exact inverse of one filter pass give whole numbers?   nice PY -B analysis/sharpened/undo.py FOLDERS_WITH_PHOTOGRAPHS > analysis/sharpened/undo.txt"""
from lib import *
from scipy.ndimage import distance_transform_edt as edt, maximum_filter as mx, minimum_filter as mn
AM = np.arange(.1, 3.001, .05); KIND = [("8", a, 0) for a in AM] + [("4", a, 0) for a in AM] + [("unsharp", a, s) for s in np.arange(.5, 3.01, .5) for a in np.arange(.25, 3.01, .25)]
def gain(k, h, w):
    u = 2 * np.pi * np.fft.fftfreq(h)[:, None]; v = 2 * np.pi * np.fft.rfftfreq(w)[None]; t, a, s = k
    if t == "8": return 1 + a * (9 - (1 + 2 * np.cos(u)) * (1 + 2 * np.cos(v)))
    if t == "4": return 1 + a * (4 - 2 * np.cos(u) - 2 * np.cos(v))
    x = np.arange(-int(4 * s + .5), int(4 * s + .5) + 1); g = np.exp(-x * x / 2 / s / s); g /= g.sum(); return 1 + a * (1 - (g[:, None, None] * np.cos(x[:, None, None] * u)).sum(0) * (g[:, None, None] * np.cos(x[:, None, None] * v)).sum(0))
def scan(a):
    "best filter, W, middle W, second kind; None if too few pixels far from cut ones"
    h, w = a.shape[:2]; best = []
    ok = []
    for c in range(3):
        z = a[..., c]; bad = (z <= 0) | (z >= 255); bad[[0, -1]] = True; bad[:, [0, -1]] = True; d = edt(~bad); busy = mx(z, 3) - mn(z, 3) >= 4; ok.append([(d >= r) & busy for r in (10, 8, 6)])
    n = [sum(o[i].sum() for o in ok) for i in range(3)]; i = next((i for i in range(3) if n[i] >= 500), None)
    if i is None: return None, n[2]
    F = [np.fft.rfft2(a[..., c]) for c in range(3)]; W = []
    for k in KIND:
        G = gain(k, h, w); z = []
        for c in range(3): x = np.fft.irfft2(F[c] / G, (h, w))[ok[c][i]]; z.append(x[np.abs(x - a[..., c][ok[c][i]]) >= 3])
        z = np.concatenate(z); W.append(abs(np.mean(np.exp(2j * np.pi * z))) if len(z) >= 500 else 0)
    W = np.array(W); j = int(W.argmax()); return (KIND[j], W[j], np.median(W[W > 0]) if (W > 0).any() else 9, n[i]), n[i]
found = lambda r: r is not None and r[1] >= .3 and r[1] >= 4 * r[2]
nm = lambda k: f"{k[0]} a={k[1]:.2f}" + (f" s={k[2]:.1f}" if k[2] else "")
if __name__ == "__main__":
    print(len(KIND), "filters"); cases = [("untouched", None)] + [(nm(k), k) for k in (("8", 1., 0), ("4", 1., 0), ("8", .5, 0), ("unsharp", 1., 1.), ("unsharp", 2., 2.))]; U = {n: a for n, a in photos(sys.argv[1:]).items()}
    for t, k in cases:
        for v in (0, 1):
            res = []
            for n, a in U.items():
                x = np.rint(128 + (a - 128) * .3); y = x if k is None else q8(each(x, lambda c: np.clip(np.fft.irfft2(np.fft.rfft2(np.pad(c, 20, mode="edge")) * gain(k, c.shape[0] + 40, c.shape[1] + 40), (c.shape[0] + 40, c.shape[1] + 40))[20:-20, 20:-20], -999, 999)))
                res.append(scan(video(y) if v else y)[0])
            h = [r for r in res if r is not None]; right = [r for r in h if found(r) and k is not None and r[0][0] == k[0] and abs(r[0][1] - k[1]) < .051 and r[0][2] == k[2]]; print(t, "| after video colours" if v else "| exact", f"| measured {len(h)} of {len(res)} | found {sum(map(found, h))} | right filter {len(right)} | middle W {np.median([r[1] for r in h]) if h else np.nan:.3f}", flush=True)
    D = "sources/community-wiki/docs/"; R = real(); R["LOCK video colours"] = (video(R["LOCK"][0]), R["LOCK"][1])
    for n, (a, m) in R.items():
        if n in ("BRILL", "SECOND") or m.mean() < .999: print(n, "| not tested:", "JPEG or reduced copy" if n in ("BRILL", "SECOND") else "lost pixels"); continue
        r, c = scan(a); print(n, f"| best {nm(r[0])} W {r[1]:.3f}, middle {r[2]:.3f}, pixels {c} | {'FOUND' if found(r) else 'nothing found'}" if r else f"| too few pixels away from cut ones ({c})", flush=True)
