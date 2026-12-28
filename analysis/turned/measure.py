"""A and B of CHECKS.txt: directions of every flat picture.   nice PY -B analysis/turned/measure.py > analysis/turned/measure.txt   (writes directions.tsv)"""
import sys, numpy as np
sys.path[:0] = ["analysis/turned"]
from scipy.ndimage import gaussian_filter, map_coordinates
def fill(a):
    m = np.isfinite(a[..., 0]).astype(float)
    if m.all(): return a.astype(np.float64)
    z = np.nan_to_num(a).astype(np.float64); out = z.copy(); left = m == 0
    for s in (.6, 1, 2, 4, 8, 32):
        w = gaussian_filter(m, s); ok = left & (w > .1); 
        for c in range(3): out[..., c][ok] = (gaussian_filter(z[..., c], s) / np.maximum(w, 1e-9))[ok]
        left &= ~ok
    out[left] = np.nanmean(a, (0, 1)); return out
def tile(h, w): m = min(h, w); return 64 if m >= 256 else 32 if m >= 96 else 16
BANDS = {64: (4, 25.6), 32: (4, 12.8), 16: (3, 8)}; LONG = {64: (8, 25.6), 32: (6.5, 13)}
def curves(a, T, band):
    "one curve of 180 directions for each tile; the group of each tile"
    H, W = a.shape[:2]; h = T // 2; N = 4 * T; y, x = np.mgrid[:T, :T] - (T - 1) / 2; r = np.hypot(y, x) / (T / 2); win = np.where(r < 1, np.cos(np.pi * r / 2) ** 2, 0)
    ks = np.arange(N / band[1], N / band[0] + .5, 1.); th = np.deg2rad(np.arange(180)); # a line along th (y up) has its detail across it: frequency (fx, fy up) = (-sin, cos)
    fx = -np.sin(th)[None] * ks[:, None]; fy = -np.cos(th)[None] * ks[:, None]      # rows run down
    P = []; G = []; V = []; q = 2 * T if T > 16 else T
    for r0 in range(0, H - T + 1, h):
        for c0 in range(0, W - T + 1, h):
            b = a[r0:r0 + T, c0:c0 + T]; V.append(b.var((0, 1)).sum()); s = 0
            for c in range(3):
                z = b[..., c]; z = (z - (z * win).sum() / win.sum()) * win; F = np.abs(np.fft.fft2(z, (N, N))) ** 2; s = s + map_coordinates(F, [fy % N, fx % N], order=1, mode="grid-wrap")
            P.append(s.astype(np.float32)); G.append(((r0 + h) // q) * 10000 + (c0 + h) // q)
    P = np.array(P); V = np.array(V); G = np.array(G); k = V > .05 * np.median(V[V > 0]) if (V > 0).any() else V > 0; P = P[k]; G = G[k]
    if not len(P): return None, None
    P = P / np.maximum(P.mean((0, 2), keepdims=True), 1e-9); D = P.mean(1); D /= D.mean(1, keepdims=True); return D, np.unique(G, return_inverse=True)[1]
def structure(a, T):
    s = 1.5; J = 0
    for c in range(3):
        gx = gaussian_filter(a[..., c], s, order=(0, 1)); gy = -gaussian_filter(a[..., c], s, order=(1, 0)); J = J + np.stack([gx * gx, gy * gy, gx * gy])
    J = np.stack([gaussian_filter(j, 2) for j in J]); d = np.hypot(J[0] - J[1], 2 * J[2]); th = (np.rad2deg(np.arctan2(2 * J[2], J[0] - J[1]) / 2) + 90) % 180; coh = d / (J[0] + J[1] + 1e-9); w = np.sqrt(d) * coh
    H, W = a.shape[:2]; q = 2 * T if T > 16 else T; r, c = np.mgrid[:H, :W]; m = 6 if min(H, W) > 60 else 3; k = np.zeros((H, W), bool); k[m:-m, m:-m] = 1; g = (r // q * 10000 + c // q)[k]; u, g = np.unique(g, return_inverse=True)
    D = np.bincount(g * 180 + np.round(th[k]).astype(int) % 180, w[k], len(u) * 180).reshape(-1, 180); f = np.fft.fft(D, axis=1); kern = np.exp(-(((np.arange(180) + 90) % 180 - 90) / 3.) ** 2 / 2); D = np.fft.ifft(f * np.fft.fft(kern / kern.sum()), axis=1).real; D /= D.sum(1, keepdims=True) / 180; return D, np.arange(len(u))
dist = lambda a, b: abs((a - b + 90) % 180 - 90)
def peaks(S): return [i for i in range(180) if S[i] >= S[np.arange(i - 10, i + 11) % 180].max()]
def fine(S, i): j = np.arange(i - 6, i + 7); w = S[j % 180] - S[j % 180].min(); return (i + (w * (j - i)).sum() / max(w.sum(), 1e-12)) % 180
def without(D, i): # LATER ADDITION 1a: the first direction taken out of every tile
    k = dist(np.arange(180), i) <= 12; E = D.copy(); E[:, k] = D[:, ~k].mean(1, keepdims=True); return E / E.mean(1, keepdims=True)
def judge(D, G, rng, copies=1000, lim=2.):
    n = G.max() + 1; S = D.mean(0); sums = np.zeros((n, 180)); np.add.at(sums, G, D); cnt = len(D); ix = np.arange(180)
    C = np.empty((copies, 180))
    for t in range(copies): C[t] = sums[np.arange(n)[:, None], (ix[None] + rng.integers(0, 180, n)[:, None]) % 180].sum(0) / cnt
    top = np.quantile(C.max(1), .99); near = 0.; mid = C.max(1).mean()
    pk = peaks(S); B = []; notes = []; nb = np.bincount(G, minlength=n)
    for t in range(200): k = rng.integers(0, n, n); B.append(sums[k].sum(0) / max(nb[k].sum(), 1))
    B = np.array(B); loc = lambda i: [(fine(b, int(max(np.arange(i - 8, i + 9), key=lambda j: b[j % 180])) % 180) - i + 90) % 180 - 90 for b in B]
    first = sorted([i for i in pk if S[i] > top], key=lambda i: -S[i]); F = {i: (fine(S, i), float(np.std(loc(i)))) for i in first}; pairs = []
    for i in first:
        E = without(D, i); R = E.mean(0); u = np.zeros((n, 180)); np.add.at(u, G, E); m = np.array([u[np.arange(n)[:, None], (np.arange(80, 101)[None] + rng.integers(0, 180, n)[:, None]) % 180].sum(0).max() / cnt for _ in range(copies)]); lp = np.quantile(m, .99); near = max(near, lp) if i != first[0] else lp
        o = [j for j in peaks(R) if dist(j, i + 90) <= 10 and R[j] > lp]; best = max(range(i + 80, i + 101), key=lambda j: R[j % 180]) % 180; notes.append((i, best, R[best], lp))
        if o:
            j = max(o, key=lambda j: R[j])
            if j not in F: F[j] = (fine(S, j), float(np.std(loc(j))))
            x, y = F[i], F[j]; off = min(dist(x[0], 0), dist(x[0], 90)), min(dist(y[0], 0), dist(y[0], 90)); right = 90 - dist(x[0], y[0])
            if (j, i) not in [(p[0], p[1]) for p in pairs]: pairs.append((i, j, right, abs(right) <= lim and min(off) > 5, max(off) <= 5, max(x[1], y[1])))
    return dict(S=S, top=top, near=near, mid=mid, first=first, F=F, pairs=pairs, n=n, tiles=cnt, notes=notes)
def classify(q, ql=None, T=64):
    if q is None or q["n"] < 6: return "cannot be judged"
    if not q["first"]: return "none"
    ax = lambda i: min(dist(q["F"][i][0], 0), dist(q["F"][i][0], 90)) <= 5; t = [p for p in q["pairs"] if p[3]]; out = ""
    if t:
        p = max(t, key=lambda p: q["S"][p[0]] + q["S"][p[1]]); a = q["F"][p[0]][0]; longok = ql is not None and any(p2[3] and min(dist(ql["F"][p2[0]][0], a), dist(ql["F"][p2[1]][0], a)) <= 4 for p2 in ql["pairs"])
        out = ("TURNED" if longok else "turned pair in fine detail only" if T > 16 else "turned, lead only (small)") + (", not settled" if p[5] > 2 else "")
    if ax(q["first"][0]): return "level" + (" with " + out if out else "")
    if out: return out
    s = [i for i in q["first"] if not ax(i)]; return ("one slant" if len(s) == 1 else "several slants") + (" beside level lines" if len(s) < len(q["first"]) else "")
def run(a, rng, copies=1000):
    a = fill(a); T = tile(*a.shape[:2]); D, G = curves(a, T, BANDS[T])
    while T > 16 and (D is None or G.max() + 1 < 6): T //= 2; D, G = curves(a, T, BANDS[T])      # 1b
    if D is None: return T, None, None, "cannot be judged"
    q = judge(D, G, rng, copies); ql = None
    if T > 16 and (any(p[3] for p in q["pairs"])): ql = judge(*curves(a, T, LONG[T]), rng, copies, 4.)
    return T, q, ql, classify(q, ql, T)
def text(q): return "; ".join(f"{q['F'][i][0]:.1f}+-{q['F'][i][1]:.1f} ({q['S'][i]:.2f})" for i in sorted(q["F"], key=lambda i: -q["S"][i])) or "-"
if __name__ == "__main__":
    from pictures import pictures
    rng = np.random.default_rng(1); f = open("analysis/turned/directions.tsv", "w"); f.write("picture\twidth\theight\ttile\tgroups\tlimit\tdirections (strength; 1 = even)\tstrongest place\tstrongest near the right angle, first direction taken out (limit)\tpairs (sum of departure from 90)\tclass\tlong detail\tsecond measure\n"); C = {}
    for n, a in pictures().items():
        T, q, ql, c = run(a, rng); b = judge(*structure(fill(a), T), rng); i = int(q["S"].argmax()) if q else 0
        row = [n, a.shape[1], a.shape[0], T, q["n"], f"{q['top']:.2f}", text(q), f"{i} ({q['S'][i]:.2f})", "; ".join(f"{x}: {y} {v:.2f} ({l:.2f})" for x, y, v, l in q["notes"]) or "-", "; ".join(f"{q['F'][p[0]][0]:.0f}/{q['F'][p[1]][0]:.0f} {p[2]:+.1f}" for p in q["pairs"]) or "-", c, (text(ql) if ql else ""), text(b) + f" | limit {b['top']:.2f}"]
        print(" | ".join(map(str, row)), flush=True); f.write("\t".join(map(str, row)) + "\n")
