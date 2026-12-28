#!/usr/bin/env python3
"""LEE: the areas without color, fitted with rectangles. Marks in CHECKS.txt. Run from the project folder:
  python3 -B analysis/lee-gray/lee_gray.py older | select | rect | ellipse | noise | grid | outline      (numpy, scipy, Pillow; no network)
Everything after "older" uses made masks only. LEE's own classes were not fitted, because the gate failed."""
import csv, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, uniform_filter
from scipy.stats import binom

N = 128
Y, X = np.mgrid[:N, :N]
I0, I1 = np.triu_indices(N)          # first and last row of every band of rows


# ---------- data
def clips():
    rgb = np.fromfile("viewer/composites/clips/lee.rgb", np.uint8).reshape(-1, 3)
    n = np.array([int(r["number"]) for r in csv.DictReader(open("transcripts/twitter/lee.csv"))])
    assert len(n) == len(rgb) and (np.diff(n) > 0).all()
    a = np.zeros((N * N, 3)); a[n] = rgb
    h = np.zeros(N * N, bool); h[n] = True
    return a.reshape(N, N, 3), h.reshape(N, N)


def older(name):
    a = np.array(Image.open("sources/community-wiki/docs/" + name).convert("RGB")).astype(float)
    return np.clip((a - 16) * 255 / 219, 0, 255), a.max(2) > 0


def classes(a, ok):
    """1 gray, -1 colored, 0 undecidable or missing"""
    s, m = np.ptp(a, 2), a.mean(2)
    return np.where(ok & (s <= 6) & (m >= 24) & (m <= 231), 1, np.where(ok & (s > 40), -1, 0))


def filled():
    a, h = clips()
    b, k = older("Lee_combined.png")
    f = k & ~h
    a = np.where(f[..., None], b, a)
    return a, h, f


# ---------- rectangles
def best(g):
    """the rectangle with the highest sum in g: sum, y0, y1, x0, x1 (ends excluded)"""
    c = np.vstack([np.zeros((1, N)), g.cumsum(0)])
    p = np.zeros((len(I0), N + 1)); p[:, 1:] = (c[I1 + 1] - c[I0]).cumsum(1)
    lo = np.minimum.accumulate(p, 1)
    d = p - lo
    i = d.argmax(); r, x1 = divmod(i, N + 1)
    x0 = p[r, :x1 + 1].argmin()
    return d[r, x1], I0[r], I1[r] + 1, x0, x1


def paint(base, R):
    m = np.full((N, N), base)
    for v, y0, y1, x0, x1 in R: m[y0:y1, x0:x1] = v
    return m


def place(w, base, R, i):
    """best rectangle at place i of the order, the others kept"""
    u = paint(base, R[:i]); seen = np.ones((N, N), bool)
    for v, y0, y1, x0, x1 in R[i + 1:]: seen[y0:y1, x0:x1] = False
    o = []
    for v in (1, -1):
        s = best(np.where(seen & (u != v), w * v, 0).astype(float))
        o.append((s[0], (v,) + tuple(int(q) for q in s[1:])))
    return max(o)


def fit(w, G):
    base = 1 if w.sum() > 0 else -1
    R = []
    for turn in range(40):
        s, r = place(w, base, R, len(R))
        if s < G: break
        R.append(r)
        for sweep in range(3):
            old = list(R); i = 0
            while i < len(R):
                s, r = place(w, base, R, i)
                if s < G: del R[i]
                else: R[i] = r; i += 1
            if R == old: break
    return base, R


def score(c, G, seeds=range(5)):
    out, k = [], []
    q = np.flatnonzero(c)
    for s in seeds:
        p = np.random.default_rng(s).permutation(q); h = len(p) // 2
        w = np.zeros(N * N, int); w[p[:h]] = c.ravel()[p[:h]]
        b, R = fit(w.reshape(N, N), G)
        out.append((paint(b, R).ravel()[p[h:]] == c.ravel()[p[h:]]).mean()); k.append(len(R))
    return np.mean(out), out, k


# ---------- made masks
def made(kind, rng, grid=0):
    while True:
        m = np.full((N, N), -1)
        if kind == "noise":
            z = gaussian_filter(rng.normal(size=(N, N)), 8, mode="wrap"); m[z > np.median(z)] = 1
        else:
            for i in range(rng.integers(4, 11)):
                wd, ht = rng.integers(6, 49), rng.integers(12, 129)
                x0, y0 = rng.integers(-wd // 2, N - wd // 2), rng.integers(-ht // 2, N - ht // 2)
                x1, y1 = x0 + wd, y0 + ht
                if grid:
                    x0, x1, y0, y1 = (int(round(v / grid)) * grid for v in (x0, x1, y0, y1))
                    x1 = max(x1, x0 + grid); y1 = max(y1, y0 + grid)
                if kind == "ellipse":
                    t = ((X + .5 - (x0 + x1) / 2) / (wd / 2)) ** 2 + ((Y + .5 - (y0 + y1) / 2) / (ht / 2)) ** 2 <= 1
                else: t = (X >= x0) & (X < x1) & (Y >= y0) & (Y < y1)
                m[t] = 1 if i % 2 == 0 else -1
        if .25 <= (m > 0).mean() <= .75: return m


def noisy(m, dec, rng):
    return np.where(dec, np.where(rng.random((N, N)) < .01, -m, m), 0)


# ---------- edges and grid
def edges(c, base, R):
    """each side of each rectangle with the range of places that fit equally well"""
    e0 = (paint(base, R) * c < 0).sum(); out = {"x": [], "y": []}
    for i, r in enumerate(R):
        for j, ax in ((1, "y"), (2, "y"), (3, "x"), (4, "x")):
            if r[j] in (0, N): continue
            lim = []
            for d in (-1, 1):
                v = r[j]
                while 0 < v + d < N:
                    q = list(r); q[j] = v + d
                    if q[2] <= q[1] or q[4] <= q[3]: break
                    if (paint(base, R[:i] + [tuple(q)] + R[i + 1:]) * c < 0).sum() != e0: break
                    v += d
                lim.append(v)
            out[ax].append(tuple(lim))
    for ax in out: out[ax] = sorted(set(out[ax]))
    return out


def grid_score(E, detail=False):
    """E: list of (lo, hi) lists for columns and rows"""
    S = []
    for p in range(4, 33):
        t = 0; ph = []
        for e in E:
            if not len(e): ph.append(None); continue
            e = np.asarray(e); w = e[:, 1] - e[:, 0]
            k = np.arange(p)[:, None]
            hit = ((k - e[:, 0]) % p <= w).sum(1)
            t += -np.log10(binom.sf(hit.max() - 1, len(e), min(1, (w.mean() + 1) / p)) + 1e-300)
            ph.append((int(hit.argmax()), int(hit.max()), len(e)))
        S.append((t, p, ph))
    m = max(S, key=lambda s: s[0])
    return m if detail else m[0]


def grid_test(E, seed, K=2000):
    E = [[q for q in e if q[1] - q[0] <= 2] for e in (E["x"], E["y"])]
    s = grid_score(E, True); rng = np.random.default_rng(seed); z = []
    for _ in range(K):
        F = []
        for e in E:
            if e:
                a = rng.integers(1, N - 2, len(e)); F.append([(v, v + q[1] - q[0]) for v, q in zip(a, e)])
            else: F.append([])
        z.append(grid_score(F))
    return s, (np.array(z) < s[0]).mean(), E


# ---------- outline against the picture's own brightness
def follow(m, L, ok):
    F = np.fft.rfft2; num = den = 0
    for ax in (0, 1):
        s = np.roll(m, -1, ax) != m; v = ok & np.roll(ok, -1, ax); d = np.abs(np.roll(L, -1, ax) - L)
        last = [slice(None)] * 2; last[ax] = N - 1; s[tuple(last)] = v[tuple(last)] = False
        cor = lambda q: np.fft.irfft2(np.conj(F(s.astype(float))) * F(q.astype(float)), (N, N))
        num = num + cor(np.where(v, d, 0)); den = den + cor(v)
    den = den.round(); keep = den >= den[0, 0] / 2; keep[0, 0] = False
    t = num[0, 0] / den[0, 0]; o = num[keep] / den[keep]
    return t, np.median(o), (o > t).mean(), int(den[0, 0])


def main_older():
    a, h = clips(); t, k = older("LEE_composite.png"); u, ku = older("Lee_combined.png")
    print("held clips", h.sum(), "| Tomas F", k.sum(), "| combined", ku.sum(), "| combined and not held", (ku & ~h).sum(),
          "| of these in Tomas F", (ku & ~h & k).sum(), "| held but not in combined", (h & ~ku).sum())
    ca = classes(a, h)
    for dy, dx in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)):
        q, kq = np.roll(t, (dy, dx), (0, 1)), np.roll(k, (dy, dx), (0, 1)); cq = classes(q, kq); b = (ca != 0) & (cq != 0)
        o = h & kq
        print(f"moved {dy:+d} rows {dx:+d} columns: same class {(ca == cq)[b].mean():.4f} of {b.sum()}; median color difference {np.median(np.abs(a - q)[o].max(1)):.1f} of {o.sum()} pixels")
    d = np.abs(t - u).max(2)[k & ku & ~h]; print("filled pixels, Tomas F against combined: largest difference", d.max() if len(d) else None)


def prepare():
    a, h, f = filled(); c = classes(a, h | f); return a, h, f, c, (a.max(2) + a.min(2)) / 2


G = 6                                # from "select"


def masks(kind, dec):
    tag = {"rect": 1, "ellipse": 2, "noise": 3}[kind]
    for i in range(20 if kind == "rect" else 10):
        rng = np.random.default_rng([tag, i]); m = made(kind, rng); yield m, noisy(m, dec, rng)


def gate(part):
    a, h, f, c, L = prepare(); dec = c != 0; ok = h | f; del c      # only the places are used here
    print("decidable places", dec.sum(), flush=True)
    if part == "select":
        for g in (6, 8, 12, 16):
            r = 0
            for i in range(10):
                for kind in ("rect", "ellipse" if i % 2 else "noise"):
                    rng = np.random.default_rng([99, i, kind == "rect"]); s = score(noisy(made(kind, rng), dec, rng), g, range(2))[0]
                    r += (s >= .97) == (kind == "rect")
            print("selection, G", g, "right side", r, "of 20", flush=True)
    elif part in ("rect", "ellipse", "noise"):
        o = [score(q, G)[0] for m, q in masks(part, dec)]
        print(f"{part}: at least 97%: {sum(v >= .97 for v in o)} of {len(o)} | scores", " ".join(f"{v:.3f}" for v in sorted(o)))
    elif part == "grid":
        r = [grid_test(edges(q, *fit(q, G)), 5, 1000) for m, q in masks("rect", dec)]
        print("no grid: found", sum(x[1] > .99 for x in r), "of 20", flush=True)
        for p in (8, 12):
            r = []
            for i in range(10):
                rng = np.random.default_rng([4, p, i]); q = noisy(made("rect", rng, p), dec, rng); r.append(grid_test(edges(q, *fit(q, G)), 5, 1000))
            print("grid of", p, ": found", sum(x[1] > .99 for x in r), "of 10 | spacing named", [x[0][1] for x in r], "| edges", [len(x[2][0]) + len(x[2][1]) for x in r], flush=True)
    else:
        r = [follow(m, L, ok) for m, q in masks("rect", dec)]
        print("masks of rectangles: follows", sum(x[2] <= .05 for x in r), "of 20")
        M = uniform_filter(np.where(ok, L, 0), 5, mode="constant") / np.maximum(uniform_filter(ok.astype(float), 5, mode="constant"), 1e-9)
        r = [follow(np.where(M > np.quantile(M[ok], t), 1, -1), L, ok) for t in np.linspace(.3, .7, 20)]
        print("masks made from the picture: follows", sum(x[2] <= .05 for x in r), "of 20")


if __name__ == "__main__":
    main_older() if sys.argv[1] == "older" else gate(sys.argv[1])
