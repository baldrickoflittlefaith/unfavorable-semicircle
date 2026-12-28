"""The pictures and 3D shapes used by search.py, all from files in the project."""
import os, sys
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ONE, SER, DOC, RD = (ROOT + p for p in ("/viewer/composites/one-offs/", "/viewer/composites/series/", "/sources/community-wiki/docs/", "/analysis/ramps/data/"))
USED = set()


def rgb(*files):
    USED.update(files); return np.concatenate([np.fromfile(f, np.uint8).reshape(-1, 3) for f in files]).astype(np.float32)


def img(f):
    USED.add(f); return np.asarray(Image.open(f).convert("RGB")).astype(np.float32)


def square(a, n=250):
    """Shrink (area average) so the longer side is n, centred on black."""
    h, w = a.shape[:2]; s = n / max(h, w); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((max(1, round(w * s)), max(1, round(h * s))), Image.BOX)
    b = np.asarray(im).astype(np.float32); o = np.zeros((n, n, 3), np.float32); y, x = (n - b.shape[0]) // 2, (n - b.shape[1]) // 2; o[y:y + b.shape[0], x:x + b.shape[1]] = b; return o


def video(f, w, h, rate=30):
    """Pixel k was shown at frame k*30/rate."""
    p = rgb(f); k = np.round((np.arange(w * h) + .5) * 30 / rate - .5).astype(int); o = np.zeros((w * h, 3), np.float32); ok = k < len(p); o[ok] = p[k[ok]]; return o.reshape(h, w, 3)


def rings(L, seed, c=(120, 145), step=12):
    """LOCK with each ring of `step` pixels round the disc's centre turned by its own random amount (nearest pixel)."""
    r = np.random.default_rng(seed); y, x = np.mgrid[:250, :250]; d, t = np.hypot(y - c[0], x - c[1]), np.arctan2(y - c[0], x - c[1])
    t = t + r.uniform(0, 2 * np.pi, 40)[(d / step).astype(int)]; i, j = (c[0] + d * np.sin(t)).round().astype(int), (c[1] + d * np.cos(t)).round().astype(int)
    ok = (i >= 0) & (i < 250) & (j >= 0) & (j < 250); o = np.zeros_like(L); o[ok] = L[i[ok], j[ok]]; return o


def pictures():
    L = img(DOC + "june_22_LOCK_version.png"); P = {"LOCK": L}
    for s in range(20): P[f"B rings {s}"] = rings(L, s)
    G = img(DOC + "june_22_GOLDEN_version.png"); P["A golden"] = square(G); h = G.shape[0] // 2
    for n, a in (("tl", G[:h, :h]), ("tr", G[:h, h:]), ("bl", G[h:, :h]), ("br", G[h:, h:])): P["A golden " + n] = square(a)
    H = video(ONE + "harvest.rgb", 750, 700); P["A harvest"] = square(H); P["A harvest top left"] = square(H[:350, :375]); P["A harvest top right"] = square(H[:350, 375:]); P["A harvest bottom"] = square(H[350:])
    for n, f, w, hh, r in (("jalvinsach", "jalvinsach", 500, 500, 30), ("rapid", "rapid", 500, 500, 30), ("stem", "stem", 1000, 1000, 30), ("port", "port", 332, 332, 25), ("run", "run", 449, 449, 25), ("node", "node", 699, 299, 25), ("cfo", "cfo", 365, 271, 25), ("gen", "gen", 240, 208, 25), ("rate", "rate", 128, 128, 30)):
        P["A " + n] = square(video(ONE + f + ".rgb", w, hh, r))
    g = ROOT + "/analysis/pictures-study/gallery/"
    for n in ("brother-512x512", "clean-512x512", "fond-200x228", "broad-1000-rows-filled"): P["A " + n.split("-")[0]] = square(img(g + n + ".png"))
    P["A brill"] = square(img(DOC + "june_22_brill_composite.jpg")); P["A delock"] = square(img(ROOT + "/analysis/widths-and-delock/pictures/delock-still-colour.png"))
    P["A photo sphere"] = square(img(DOC + "Hand_With_Reflecting_Sphere.jpg")); P["A photo imgur"] = square(img(ROOT + "/sources/web-finds/imgur/Crvtpup.jpg"))
    return P


def short(d):
    """The shorter comparison set in plan.txt."""
    no = {f"B rings {i}" for i in range(10, 20)} | {f"C dual rings {i}" for i in range(5, 8)} | {"A " + n for n in ("golden", "harvest", "port", "node", "gen", "rate", "fond", "delock")}; return {k: v for k, v in d.items() if k not in no}


def points(a, hold=1): return np.unique(a[::hold].astype(np.uint8), axis=0).astype(np.float32)


def slabs(P, seed):
    """DUAL with rings round its blue axis turned by random amounts, in layers: same outline by radius, layout destroyed."""
    r = np.random.default_rng(seed); c = (P.min(0) + P.max(0)) / 2; d, t = np.hypot(P[:, 0] - c[0], P[:, 1] - c[1]), np.arctan2(P[:, 1] - c[1], P[:, 0] - c[0])
    t = t + r.uniform(0, 2 * np.pi, 60)[(d / 14).astype(int)]; return np.stack([c[0] + d * np.cos(t), c[1] + d * np.sin(t), P[:, 2]], 1).astype(np.float32)


def shapes():
    D = points(rgb(*[f"{SER}dual-{i}.rgb" for i in range(10)])); S = {"DUAL": D}
    S["C locus piece"] = points(rgb(RD + "locus-0.s2.rgb", RD + "locus-1.s2.rgb")); S["C breadth"] = points(rgb(RD + "breadth-0.s1.rgb"))
    S["C fend"] = points(rgb(*[f"{SER}fend-{i}.rgb" for i in range(1, 20)])); S["C root"] = points(rgb(ONE + "root.rgb")); S["C jalvinsach"] = points(rgb(ONE + "jalvinsach.rgb"))
    for s in range(8): S[f"C dual rings {s}"] = slabs(D, s)
    return S


def planted(L, noise, seed, tilt=True):
    """A made-up DUAL: the picture's smoothed brightness as height, plus `noise` (share of points) of random blades and lumps, turned to a random angle."""
    from search import blur
    r = np.random.default_rng(1000 + seed); g = blur(L.mean(2), 4); g = g / g.max() * 90; y, x = np.mgrid[:250, :250]; m = g > 4
    A = np.stack([x[m], 250 - y[m], g[m]], 1); B = np.stack([x[m], 250 - y[m], 0 * g[m]], 1); Q = np.concatenate([A, B]); n = int(len(Q) * noise / (1 - noise)); ex = []
    while sum(map(len, ex)) < n:
        c = Q[r.integers(len(Q))]; ax = r.normal(size=(3, 3)); ax /= np.linalg.norm(ax, axis=1, keepdims=True); u = r.uniform(-1, 1, (3000, 3)) * r.uniform((20, 5, 2), (70, 20, 10)); f = np.arange(3000) % 3; u[np.arange(3000), f] = np.sign(u[np.arange(3000), f]) * np.abs(u).max(0)[f]; ex.append(c + u @ ax)
    Q = np.concatenate([Q] + ([np.concatenate(ex)[:n]] if ex else [])); q, _ = np.linalg.qr(r.normal(size=(3, 3)))
    return ((Q - Q.mean(0)) @ (q if tilt else np.eye(3))).astype(np.float32)


if __name__ == "__main__":      # writes the list of files used
    pictures(); shapes(); open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "inputs-list.txt"), "w").write("".join(sorted(f.replace(ROOT + "/", "") + "\n" for f in USED)))
