"""Shared: the panels as class maps. A class is one of a panel's own dot colours; -1 = masked (DUAL's pixels, the text line, colours outside the list).   PY -B analysis/undither/panels.py > analysis/undither/panels.txt"""
import numpy as np
from PIL import Image
def raw():
    G = np.asarray(Image.open("sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB")).astype(int)
    d = np.concatenate([np.fromfile(f"viewer/composites/series/dual-{i}.rgb", np.uint8).reshape(-1, 3) for i in range(10)])
    D = d[np.minimum(np.arange(769 * 769) * 2 + 1, len(d) - 1)].reshape(769, 769, 3).astype(int)      # as analysis/speckle/build.py
    return G, D
def classes(a, ok, share=.01, near=48, bright=0):
    "black, and each exact colour with at least `share` of the lit places; others go to the nearest class within `near` levels in every channel, else -1"
    lit = a.max(2) > 40; u, c = np.unique(a[ok & lit], axis=0, return_counts=True); u, c = u[np.argsort(-c)], np.sort(c)[::-1]
    C = [np.zeros(3, int)]
    for v, n in zip(u, c):
        if n >= share * c.sum() and v.max() >= bright and all(abs(v - w).max() > 24 for w in C): C.append(v)
    C = np.array(C); d = abs(a[:, :, None] - C[None, None]).max(3); y = d.argmin(2); y[d.min(2) > near] = -1; y[~ok] = -1; y[~lit & ok] = 0
    return y, C
def load():
    G, D = raw(); r, c = np.mgrid[:769, :769]; P = {}
    own = (abs(G - D).max(2) <= 6) & (G.max(2) > 40)                 # a lit pixel with DUAL's colour at the same row and column
    odd = (r % 2 == 1) & (c % 2 == 1)
    P["top left"] = (0, 376, 0, 384, ~own & ~odd, 0)
    P["top right"] = (0, 363, 385, 769, ~own & ~odd & ~((r <= 103) & (c >= 642) & (r % 2 == 0) & (c % 2 == 1)), 0)
    P["bottom left"] = (386, 674, 0, 384, ~own, 0)
    B = G.copy(); B[G.max(2) < 200] = 0                            # for "bright dots": a dark dot is no bright dot
    P["bottom right"] = (385, 674, 385, 769, ~own & ~odd, 0)
    P["bottom right, bright dots"] = (385, 769, 385, 769, ~own & ~odd, 200)
    for k, n in ((0, "strip, even rows"), (1, "strip, odd rows")): P[n] = (676, 769, 0, 384, r % 2 == k, 200)
    out = {}
    for n, (a, b, e, f, ok, br) in P.items():
        g = G[a:b, e:f]; y, C = classes((B if br else G)[a:b, e:f], ok[a:b, e:f], bright=br); out[n] = dict(raw=g, y=y, C=C, off=(a, e))
    return out
def rounded(a, ok, share=.01, top=13):
    "HARVEST and JALVINSACH, whose colours carry the video's noise: every channel rounded to 0, 128 or 255; colours with 1% or more of the lit places are classes, the 13 commonest at most; others go to the nearest class"
    L = np.array([(i, j, k) for i in (0, 128, 255) for j in (0, 128, 255) for k in (0, 128, 255)]); k = abs(a[:, :, None] - L[None, None]).max(3).argmin(2); k[a.max(2) <= 40] = 0; n = np.bincount(k[ok & (k > 0)], minlength=27)
    C = np.array([L[0]] + [L[i] for i in np.argsort(-n)[:top] if n[i] >= share * n.sum()]); y = abs(L[k][:, :, None] - C[None, None]).sum(3).argmin(2); y[~ok] = -1; return y, C
def extra():
    "HARVEST (700 wide, repeats taken out) and JALVINSACH with its rows put back"
    import sys; sys.path.insert(0, "analysis/jalvinsach-whole"); import common as J
    H = J.HV; r, c = np.mgrid[:700, :700]; g = (r % 2 == 1) & (c % 2 == 1); flag = (r >= 38) & (r < 138) & (c >= 34) & (c < 152); out = {}
    for n, (a, b, e, f, ok) in {"HARVEST top left, first": (2, 320, 0, 373, ~g & ~flag), "HARVEST top left, second": (2, 320, 0, 373, g & ~flag), "HARVEST top right": (2, 288, 376, 700, g | ~g), "HARVEST bottom": (330, 626, 0, 700, g | ~g)}.items():
        y, C = rounded(H[a:b, e:f], ok[a:b, e:f]); out[n] = dict(raw=H[a:b, e:f], y=y, C=C, off=(a, e))
    s = np.load("analysis/jalvinsach-whole/shifts.npz")["s"]; a = J.J[1:]; ok = np.ones((249, 1000), bool); ok[:, J.GRID] = False; ok[:, J.LINES] = False; ok[5::12] = False      # row 6, 18 ... of the picture
    back = lambda z: np.stack([np.roll(q, -k, 0) for q, k in zip(z, s)]); y, C = rounded(back(a), back(ok)); out["JALVINSACH, rows moved back"] = dict(raw=back(a), y=y, C=C, off=(1, 0)); return out
def everything(): return {**load(), **extra()}
if __name__ == "__main__":
    for n, p in everything().items():
        y = p["y"]; C = p["C"]; m = y >= 0; print(n, y.shape, "usable places %d (%.1f%%)" % (m.sum(), 100 * m.mean()))
        for k in range(len(C)): print("    %-16s %6d  %.2f%%" % (",".join(map(str, C[k])), (y == k).sum(), 100 * (y == k).sum() / m.sum()))
