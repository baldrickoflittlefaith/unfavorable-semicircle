"""Test 4, sources smaller than the old search can see: the whole source slid over each part.   PY -B analysis/rerun-pictures/t4_small.py PICS.npz real|control [OUT]
Second pictures and halves are closed up; first pictures are read on their full rows (the rows that hold no place of the second)."""
import sys, numpy as np, time; sys.path.insert(0, "analysis/woven-sources"); from common import parts, sources, targets, turn, TN, LATER
from scipy.fft import rfft2, irfft2, next_fast_len as nf
Z = np.load(sys.argv[1]); PT = {}; r = np.random.default_rng(21)
for k, (v, m, y0, x0, w) in parts(Z).items():
    if "bottom right" in k: continue
    if "first" in k: ys = np.flatnonzero(m.all(1)); xs = np.arange(m.shape[1]); st = (2, 1)
    else: ys = np.flatnonzero(m.any(1)); xs = np.flatnonzero(m.any(0)); st = (2, 2) if "second" in k else (2, 1) if w == "JALVINSACH" else (1, 2)
    a = v[np.ix_(ys, xs)]; T = {n: t.astype(np.float32) for n, t in targets(a, w).items() if n != "bright"}; h, wd = a.shape[:2]; n = (nf(h), nf(wd))
    PT[k] = (T, {q: rfft2(t, n) for q, t in T.items()}, st, n, h, wd, w)
def box(a, h, w):
    c = np.pad(np.cumsum(np.cumsum(a, 0, dtype=np.float64), 1), ((1, 0), (1, 0))); return c[h:, w:] - c[:-h, w:] - c[h:, :-w] + c[:-h, :-w]
V = {}
def spread(k, tn, q):
    "detail left in a q x q square after row and column averages, by corner"
    if (k, tn, q) not in V:
        x = PT[k][0][tn]; R = box(x, 1, q); C = box(x, q, 1); V[k, tn, q] = np.maximum(box(x * x, q, q) - box(R * R, q, 1) / q - box(C * C, 1, q) / q + box(x, q, q) ** 2 / q / q, 0)
    return V[k, tn, q]
def look(S, only=None):
    "best place of source S (h x w x 3, under 0 = never shown) in each part: J, and the choice of A alone and B alone"
    s0 = np.where(S < 0, 0, S); s0 = np.dstack([s0, s0.max(2)]); D = {}; tried = 0
    for k, (T, FT, st, n, h, wd, w) in PT.items():
        if only and k != only: continue
        var = [("closed x%d" % f, np.kron(s0, np.ones((f, f, 1), s0.dtype)), 0, 0) for f in (1, 2, 4)] + [("same", s0, p, q) for p in range(st[0]) for q in range(st[1])]; best = {}
        for vn, a, p, q0 in var:
            for u in range(8):
                b = turn(a, u); b = b[p::st[0], q0::st[1]] if vn == "same" else b; H, W = b.shape[:2]; q = max(min(H, W) // 4, 5)
                if H > h or W > wd or min(H, W) < 16: continue
                ny, nx = H // q, W // q; b = b[:ny * q, :nx * q]
                for ci, cn in enumerate(("red", "green", "blue", "brightest")):
                    for lv in (96, 160, 224):
                        x = (b[..., ci] >= lv).astype(np.float32)
                        if not .03 <= x.mean() <= .97: continue
                        B = x.reshape(ny, q, nx, q).transpose(0, 2, 1, 3); B = B - B.mean(2, keepdims=True) - B.mean(3, keepdims=True) + B.mean((2, 3), keepdims=True); ck = (np.add.outer(np.arange(ny), np.arange(nx)) % 2)[..., None, None]; e = []
                        for g in (0, 1): t = (B * (ck == g)).transpose(0, 2, 1, 3).reshape(ny * q, nx * q); e.append((np.conj(rfft2(t, n)), float((t * t).sum())))
                        if min(e[0][1], e[1][1]) < 10: continue
                        for tn in T:
                            v = spread(k, tn, q); sh = (h - ny * q + 1, wd - nx * q + 1); z = []
                            for g in (0, 1):
                                d = np.zeros(sh)
                                for i in range(ny):
                                    for j in range(nx):
                                        if (i + j) % 2 == g: d += v[i * q:i * q + sh[0], j * q:j * q + sh[1]]
                                z.append(irfft2(FT[tn] * e[g][0], n)[:sh[0], :sh[1]] / np.sqrt(np.maximum(d, .01 * q * q * ny * nx / 2) * e[g][1]))
                            A, C = z; J = np.where(A * C > 0, np.minimum(abs(A), abs(C)), 0); tried += J.size
                            for key, m in (("J", J), ("A", abs(A)), ("B", abs(C))):
                                i = int(m.argmax()); 
                                if key not in best or m.flat[i] > best[key][0]: y, x_ = divmod(i, sh[1]); best[key] = (float(m.flat[i]), vn, p, q0, u, y, x_, tn, cn, lv, float(A[y, x_]), float(C[y, x_]))
        if best: D[k] = best
    return D, tried
near = lambda a, b: a[1:5] == b[1:5] and abs(a[5] - b[5]) <= 2 and abs(a[6] - b[6]) <= 2
SZ = {"REVI": (32, 32), "FMI": (92, 78), "BRING": (147, 147)}; ALL = sources(Z); LK = [k for k in ALL if k in ("PORT", "RUN", "CFO", "GEN", "NODE") or k.startswith("shuffled")]
def cut(a, h, w, lost=False):
    for _ in range(200):
        y, x = r.integers(0, a.shape[0] - h + 1), r.integers(0, a.shape[1] - w + 1); c = a[y:y + h, x:x + w].copy()
        if (c.max(2) >= 96).mean() > .05 and c.max(2).std() > 5: break
    if lost: c[(np.add.outer(np.arange(h), np.arange(w)) % 2) == 1] = -1
    return c, y, x
bars = {}; t0 = time.time(); mode = sys.argv[2]; one = {"GOLDEN top right, second": "DUAL", "HARVEST flag, first": "DEPTH"}
for s, (h, w) in SZ.items():
    L = []
    for e in range(20): L.append(look(cut(ALL[LK[e % len(LK)]], h, w, s == "BRING")[0]) if mode == "real" else ({}, 0)) if mode == "real" else None
    if mode == "real":
        D, tr = look(Z[s]); print(f"\n{s} {w} x {h}: places x settings {tr:.2e}; luck cuts 20 ({time.time() - t0:.0f} s)", flush=True)
        for k in PT:
            if k not in D: print(f"   {k}: not measured (the source does not fit, or no level leaves detail)"); continue
            b = sorted(q[k]["J"][0] for q, _ in L if k in q); d = D[k]; bar = b[-1]; ag = near(d["A"], d["B"]); print(f"   {k}: J {d['J'][0]:.3f}, bar {bar:.3f} (middle of luck {np.median(b):.3f}, {len(b)} cuts), x{d['J'][0] / bar:.2f}; halves agree {ag}{'  HIT' if ag and d['J'][0] >= 1.2 * bar else '  above the bar' if d['J'][0] > bar else ''}; best: {d['J'][1:]}", flush=True); print(f"#bar {s}|{k}|{bar}")
    else:
        for l in open(sys.argv[3]):
            if l.startswith("#bar"): a, b, c = l[5:].split("|"); bars[a, b] = float(c)
        for k, src in one.items():
            hit = place = m = 0; js = []
            for e in range(20):
                a = ALL[src]; c, y, x = cut(a, h, w, s == "BRING")
                if k.startswith("GOLDEN"):                                       # DUAL's column c lies at whole-picture column 1152 - c, same row
                    y = int(r.integers(0, 376 - h)); x = int(r.integers(1152 - 768, 768 - w)); c = a[y:y + h, x:x + w].copy(); 
                else: y = int(r.integers(2, max(3, 138 - h))) if h < 136 else 2; x = int(r.integers(0, 372 - w)); c = a[y:y + h, x:x + w].copy()
                if s == "BRING": c[(np.add.outer(np.arange(h), np.arange(w)) % 2) == 1] = -1
                D, _ = look(c, k)
                if k not in D: continue
                m += 1; d = D[k]; J = d["J"]; js.append(J[0]); true = (y // 2, (1152 - (x + w - 1) - 386) // 2, 4) if k.startswith("GOLDEN") else ((y - 2) // 2, x, 0); right = J[1] == "same" and J[4] == true[2] and abs(J[5] - true[0]) <= 2 and abs(J[6] - true[1]) <= 2; place += right; hit += right and near(d["A"], d["B"]) and J[0] >= 1.2 * bars.get((s, k), 9)
            print(f"control {s} size {w} x {h}, cuts of {src} in {k}: measured {m} of 20, right place {place}, hits by the marks {hit}; J {np.round(sorted(js), 2).tolist()}, bar {bars.get((s, k), float('nan')):.3f}", flush=True)
