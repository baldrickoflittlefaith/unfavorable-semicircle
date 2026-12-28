"Test 3, second route.   PY -B analysis/rerun-pictures/t3_second.py GALLERY.npz A=B ...   (names as in the gallery; shares no code with 12_similarity.py)"
import sys, numpy as np
from scipy.ndimage import gaussian_filter as gf
from scipy.signal import fftconvolve as conv
z = np.load(sys.argv[1]); WANT = [a.split("=") for a in sys.argv[2:]]; rng = np.random.default_rng(4)
light = lambda a: (np.nanmax(a, 2) + np.nanmin(a, 2)) / 2 if a.ndim == 3 else a
def grid(a, n):
    "area average on a grid whose longer side is n cells; a cell needs a third of its pixels"
    h, w = a.shape; f = n / max(h, w); H, W = max(6, round(h * f)), max(6, round(w * f)); ok = ~np.isnan(a); v = np.where(ok, a, 0.)
    def red(x):
        for ax, m in ((0, H), (1, W)):
            L = x.shape[ax]; c = np.concatenate([np.zeros_like(np.take(x, [0], ax)), np.cumsum(x, ax)], ax); e = np.linspace(0, L, m + 1); i = np.floor(e).astype(int).clip(0, L); j = np.minimum(i + 1, L); t = (e - i).reshape([-1 if k == ax else 1 for k in (0, 1)]); q = np.take(c, i, ax) * (1 - t) + np.take(c, j, ax) * t; x = np.diff(q, axis=ax)
        return x
    s, n_ = red(v), red(ok.astype(float)); return np.where(n_ > .33 * h * w / H / W, s / np.maximum(n_, 1e-9), np.nan)
def fine(a, s=3.):
    ok = ~np.isnan(a); v = np.where(ok, a, 0); return np.where(ok, a - gf(v, s) / np.maximum(gf(ok.astype(float), s), 1e-3), np.nan)
def halves(p, q, dy, dx):
    "cells of the overlap, q moved by dy, dx over p; chessboard of 8 cells fixed to p"
    H, W = p.shape; h, w = q.shape; y0, y1, x0, x1 = max(0, dy), min(H, dy + h), max(0, dx), min(W, dx + w); a = p[y0:y1, x0:x1]; b = q[y0 - dy:y1 - dy, x0 - dx:x1 - dx]; k = (np.add.outer(np.arange(y0, y1) // 8, np.arange(x0, x1) // 8) % 2).astype(bool); ok = ~np.isnan(a + b); return a, b, ok & k, ok & ~k
def r(a, b, m): return np.corrcoef(a[m], b[m])[0, 1] if m.sum() > 25 and a[m].std() > 1e-6 and b[m].std() > 1e-6 else 0.
def maps(p, q, half):
    "likeness at every shift over the cells of p in one half of the chessboard"
    k = np.add.outer(np.arange(p.shape[0]) // 8, np.arange(p.shape[1]) // 8) % 2 == half; m = (~np.isnan(p) & k).astype(float); v = np.where(m > 0, p, 0.); n = (~np.isnan(q)).astype(float); u = np.where(n > 0, q, 0.); f = lambda a, b: conv(a, b[::-1, ::-1]); c = f(m, n); d = np.maximum(c, 1)
    sx, sy = f(v, n), f(m, u); cv = f(v, u) - sx * sy / d; vx = f(v * v, n) - sx ** 2 / d; vy = f(m, u * u) - sy ** 2 / d; return np.where((vx > 1e-3 * d) & (vy > 1e-3 * d), cv / np.sqrt(np.maximum(vx * vy, 1e-9)), 0), c
def look(A, B):
    p = grid(A, 64); p = (p - np.nanmean(p)) / np.nanstd(p); best = [(-1,), (-1,)]; keep = {}
    for i, f in enumerate(np.linspace(.5, 1, 11)):
        q0 = grid(B, 64 * f); q0 = (q0 - np.nanmean(q0)) / np.nanstd(q0)
        for u in range(8):
            q = np.rot90(q0, u % 4); q = q[:, ::-1] if u > 3 else q; keep[i, u] = q; lim = .4 * min(np.isfinite(p).sum(), np.isfinite(q).sum()) / 2
            for g in (0, 1):
                R, c = maps(p, q, g); s = np.where(c >= lim, np.arctanh(np.clip(np.abs(R), 0, .999)) * np.sqrt(c), 0); j = int(s.argmax())
                if s.flat[j] > best[g][0]: y, x = divmod(j, s.shape[1]); best[g] = (s.flat[j], i, u, y - q.shape[0] + 1, x - q.shape[1] + 1, np.sign(R.flat[j]), R.flat[j])
    out = []; pf = fine(p)
    for g in (0, 1):
        _, i, u, dy, dx, sg, own = best[g]; q = keep[i, u]; a, b, k1, k0 = halves(p, q, dy, dx); other = k0 if g else k1; out.append((sg * r(a, b, other), sg * r(*halves(pf, fine(q), dy, dx)[:2], other & np.isfinite(halves(pf, fine(q), dy, dx)[0] + halves(pf, fine(q), dy, dx)[1])), abs(own)))
    A_, B_ = best; ca = [t[3] + keep[t[1], t[2]].shape[0] / 2 for t in best], [t[4] + keep[t[1], t[2]].shape[1] / 2 for t in best]; near = A_[2] == B_[2] and abs(ca[0][0] - ca[0][1]) <= 3 and abs(ca[1][0] - ca[1][1]) <= 3 and abs(A_[1] - B_[1]) <= 2
    return np.mean([o[0] for o in out]), np.mean([o[1] for o in out]), near, [tuple(int(v) for v in t[1:5]) for t in best]
P = {k: light(np.where(np.isfinite(z[k].astype(float)), z[k].astype(float), np.nan)) for k in z.files}; F = "FULLBRILL" if "FULLBRILL" in P else "BRILL"
rel = [{F, "BRINE", "BRILL 49999", "NIL"}, {"LOCK", "RELOCK"}, {"HARVEST-topleft", "HARVEST-bottom", "DEPTH"}]; fam = lambda k: k.split()[0].split("-")[0]
related = lambda a, b: fam(a) == fam(b) or any(a in s and b in s for s in rel) or {fam(a), fam(b)} in ({"HARVEST", "DEPTH"}, {"GOLDEN", "DUAL"})
say = lambda n, t: f"{n}: held out {t[0]:.2f}, detail {t[1]:.2f}, halves agree {t[2]} {t[3]}"
print(say("known " + F + " = BRINE", look(P[F], P["BRINE"])), flush=True)
def planted(shape_of, e):
    q = P[shape_of]; h, w = q.shape; H = rng.uniform(.6, 1) * 1000; hh, ww = int(H * h / max(h, w)), int(H * w / max(h, w)); y, x = rng.integers(0, 1001 - hh), rng.integers(0, 1001 - ww); c = P[F][y:y + hh, x:x + ww]; g = c[(np.arange(h) * hh // h)][:, np.arange(w) * ww // w]; return np.rot90(np.where(np.isnan(q), np.nan, g), int(rng.integers(4)))
for k in sorted({n for p in WANT for n in p} & {"FMI", "S17", "S16", "REVI", "STRAND", "BRING", "EL", "RIA"}):
    for e in range(4 if len(WANT) > 1 else 8): print(say(f"planted: window of {F} as {k} {e}", look(P[F], planted(k, e))), flush=True)
for a, b in WANT:
    t = look(P[a], P[b]); L = []
    for k in P:
        for m in (a, b):
            if k not in (a, b) and not related(k, m): x, y = (P[k], P[m]) if np.isfinite(P[k]).sum() >= np.isfinite(P[m]).sum() else (P[m], P[k]); L.append((look(x, y), f"{k} = {m}"))
    h = sorted(L, key=lambda v: -v[0][0]); d = sorted(L, key=lambda v: -v[0][1]); ok = t[0] > h[0][0][0] and t[1] > d[0][0][1] and t[2]
    print(say(f"PAIR {a} = {b}", t), f"| luck pairs {len(L)}: held out best {h[0][0][0]:.2f} ({h[0][1]}), {sum(v[0][0] >= t[0] for v in L)} as good; detail best {d[0][0][1]:.2f} ({d[0][1]}), {sum(v[0][1] >= t[1] for v in L)} as good; halves agree in {sum(v[0][2] for v in L)} |", "PASS" if ok else "does not pass", flush=True)
