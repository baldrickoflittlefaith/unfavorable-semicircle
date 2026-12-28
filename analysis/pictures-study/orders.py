"""Test other fill orders (diagonal, zigzag, spiral, serpentine, columns, Hilbert, Z-order) for square videos.
Score: mean correlation between neighbouring pixels that are far apart in time. Usage: orders.py SIDE OUTDIR FILE"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pic import load, levels, save


def orders(n):
    y, x = np.mgrid[:n, :n].reshape(2, -1)
    d = x + y; e = x - y
    r = np.maximum(np.abs(2 * x - n + 1), np.abs(2 * y - n + 1))
    ang = np.arctan2(2 * y - n + 1, 2 * x - n + 1)
    o = {"rows": np.lexsort((x, y)), "serpentine": np.lexsort((np.where(y % 2, -x, x), y)),
         "diagonal": np.lexsort((x, d)), "zigzag": np.lexsort((np.where(d % 2, -x, x), d)),
         "antidiagonal": np.lexsort((x, e)), "antizigzag": np.lexsort((np.where(e % 2, -x, x), e)),
         "wrapdiag": np.lexsort((x, d % n)), "wrapanti": np.lexsort((x, e % n)), "wrapdiag-y0": np.lexsort((y, e % n)),
         "spiral-in": np.lexsort((ang, -r)), "spiral-out": np.lexsort((ang, r)), "radius": np.lexsort((ang, (2 * x - n + 1) ** 2 + (2 * y - n + 1) ** 2))}
    b = max(1, int(np.ceil(np.log2(n))))
    z = sum((((x >> i) & 1) << (2 * i)) | (((y >> i) & 1) << (2 * i + 1)) for i in range(b))
    o["zorder"] = np.argsort(z)
    hx, hy, h = x.copy(), y.copy(), np.zeros(len(x), np.int64)
    s = 1 << (b - 1)
    while s:
        rx, ry = (hx & s) > 0, (hy & s) > 0
        h += s * s * ((3 * rx) ^ ry)
        f = ~ry & rx; hx[f], hy[f] = s - 1 - hx[f] % s, s - 1 - hy[f] % s
        t = ~ry; hx[t], hy[t] = hy[t].copy(), hx[t].copy()
        s >>= 1
    o["hilbert"] = np.argsort(h, kind="stable")
    return o


def score(im, tm, gap):
    out = []
    z = (im - im.mean((0, 1))) / (im.std((0, 1)) + 1e-9)
    for ax in (0, 1):
        a, b = (z[1:], z[:-1]) if ax == 0 else (z[:, 1:], z[:, :-1])
        ta, tb = (tm[1:], tm[:-1]) if ax == 0 else (tm[:, 1:], tm[:, :-1])
        k = np.abs(ta - tb) > gap
        if k.sum() > 100: out.append((a * b).mean(-1)[k].mean())
    return max(out) if out else float("nan")


if __name__ == "__main__":
    n, out, f = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    px = load([f])[:n * n]
    if len(px) < n * n: px = np.pad(px, ((0, n * n - len(px)), (0, 0)))
    res = []
    for name, o in orders(n).items():
        im = np.zeros((n * n, 3), np.float32); im[o] = px; im = im.reshape(n, n, 3)
        tm = np.zeros(n * n, np.int64); tm[o] = np.arange(n * n); tm = tm.reshape(n, n)
        s = score(im, tm, 2)
        res.append((s, name)); save(levels(im), f"{out}/{os.path.basename(f)[:-4]}-{name}.png", max(1, 420 // n))
    print(os.path.basename(f), n, " ".join(f"{b}:{a:.3f}" for a, b in sorted(res, reverse=True)))
