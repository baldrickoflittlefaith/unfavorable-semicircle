"""T2 and T4: are the rectangles windows of a list of colours, whatever the row length? Marks in CHECKS.txt.
   nice python3 -B analysis/flags/lists.py SCRATCH > analysis/flags/lists.txt ; the same with "sat" > lists-sat.txt     (torch on the graphics card, under 3 GB)"""
import sys, re, glob, colorsys, time, json
import numpy as np, torch
sys.path.insert(0, "analysis/flags"); from rects import RH, RN, RG, z
SC = sys.argv[1]; QUICK = "quick" in sys.argv; SAT = "sat" in sys.argv; dev = "cuda"; torch.set_grad_enabled(False); C = "viewer/composites/"
rd = lambda p: np.fromfile(p, np.uint8).reshape(-1, 3)
num = lambda p: int(re.search(r"-(\d+)b?\.rgb", p)[1])
src = []
for s in "dual locus breadth fend slim broad brother clean fond".split(): src.append((s.upper(), np.concatenate([rd(p) for p in sorted(glob.glob(C + f"series/{s}-*.rgb"), key=num)])))
src.append(("MOTH 0", rd(C + "series/moth-0.rgb"))); src.append(("NUMBERED", np.concatenate([rd(p) for p in sorted(glob.glob(C + "series/numbered-*.rgb"))])))
for s in ("belt", "brine", "brother"): src.append(("newing " + s if s != "brine" else "BRINE", rd(C + s + ".rgb")))
for p in sorted(glob.glob(C + "one-offs/*.rgb") + glob.glob(C + "clips/*.rgb")):
    n = p.split("/")[-1][:-4]
    if n not in ("root", "relock", "harvest", "node"): src.append((n, rd(p)))                       # ROOT is LOCUS 12, RELOCK is LOCK
for n in [m for m in z.files if m not in ("NODE", "DEPTH", "HARVEST")]:                                                              # the columns of every known picture, read as rows
    a = np.clip(z[n], 0, 255).astype(np.uint8)
    if min(a.shape[:2]) >= 50: src.append((n + ", columns", a.transpose(1, 0, 2).reshape(-1, 3)))
short = [n for n, a in src if len(a) < 44 * 50]; src = [q for q in src if len(q[1]) >= 44 * 50]
print("sources", len(src), "frames", sum(len(a) for _, a in src), "| too short for 44 rows of 50:", ", ".join(short), flush=True)
names = [n for n, _ in src]; start = np.cumsum([0] + [len(a) for _, a in src]); allc = np.concatenate([a for _, a in src])
def cone(a):                                                                 # hue and highest channel kept, lowest channel = 0.14 x highest + 7.8, as in HARVEST (colours.txt)
    a = a.astype(np.float32); hi, lo = a.max(-1, keepdims=True), a.min(-1, keepdims=True); new = np.minimum(.14 * hi + 7.8, hi); return new + (a - lo) * (hi - new) / np.maximum(hi - lo, 1)
if SAT:
    for i in range(0, len(allc), 2000000): allc[i:i + 2000000] = cone(allc[i:i + 2000000]).round()
def where(t): i = int(np.searchsorted(start, t, "right") - 1); return names[i], int(t - start[i])
full = torch.tensor(allc, device=dev).float(); cs = torch.cat([torch.zeros(1, 3, device=dev, dtype=torch.float64), full.double().cumsum(0)]); n = len(full); sid_full = torch.tensor(np.repeat(np.arange(len(src)), np.diff(start)), device=dev, dtype=torch.int16)
def grid(win, st=24):
    t = torch.arange(0, n, st, device=dev); a = (t - win // 2).clamp(0); b = (t + win // 2).clamp(max=n); return ((cs[b] - cs[a]) / (b - a)[:, None]).float(), sid_full[t].int()
grids = [(96, *grid(96))]; del cs
rng = np.random.default_rng(1)
# targets
def shuf(a, k): return [("shuffled %d" % i, a[rng.permutation(len(a))]) for i in range(k)]
def pieces(h, w, ban, k=10):
    o = []; names_ = [m for m in z.files if not any(b in m for b in ban)]
    while len(o) < k:
        m = names_[rng.integers(len(names_))]; a = z[m]
        if a.shape[0] < h or a.shape[1] < w: continue
        y, x = rng.integers(a.shape[0] - h + 1), rng.integers(a.shape[1] - w + 1); q = a[y:y + h, x:x + w].astype(np.float32)
        if (q < 0).mean() > .02 or q.mean(1).std(0).mean() < 5: continue
        o.append((f"piece of {m} {y},{x}", np.maximum(q, 0)))
    return o
def planted(k=24):
    o = []; L = ["DUAL", "LOCUS", "BREADTH", "FEND", "stem", "cullet", "point", "diagonal"]; h, w = 99, 74
    while len(o) < k:
        nm = L[len(o) % len(L)]; a = src[names.index(nm)][1]; W = int(rng.integers(200, 2001)); sr, sc = int(rng.integers(1, 5)), int(rng.integers(1, 5)); f = 1.0; fy, fx = rng.uniform(0, 1, 2)
        rh, rw = int(np.ceil(h / f)) + 2, int(np.ceil(w / f)) + 2
        if (rh * W * sr + rw * sc) >= len(a) or W * sr / f > 12000 or W * sr / f < 50: continue
        t = int(rng.integers(0, len(a) - rh * W * sr - rw * sc)); p = a[t + np.arange(rh)[:, None] * W * sr + np.arange(rw)[None] * sc].astype(np.float32)
        yy = np.arange(h) + .5 + fy; xx = np.arange(w) + .5 + fx; box = max(1 / f, 1.)
        def rs(v, n_, N): m = np.maximum(0, box - np.abs(v[:, None] - (np.arange(N)[None] + .5))); return m / m.sum(1, keepdims=True)
        q = np.einsum("ij,jkc,lk->ilc", rs(yy, h, rh), p, rs(xx, w, rw)); alt = len(o) % 2 == 1 if len(o) < 8 else bool(rng.integers(2))
        if SAT: q = cone(q); alt = True
        elif alt:
            hue, sat = rng.uniform(0, 1), rng.uniform(1.3, 3)
            q = np.array([[(lambda H, S, V: colorsys.hsv_to_rgb((H + hue) % 1, min(1, S * sat), V))(*colorsys.rgb_to_hsv(*(c / 255))) for c in r] for r in q], np.float32) * 255
        o.append((f"planted {nm} W{W} rows {sr} cols {sc} moved by {fy:.2f}, {fx:.2f}{' colours changed' if alt else ''}|{start[names.index(nm)] + t}|{W * sr / f:.2f}|{sc / f:.2f}", np.clip(q + rng.normal(0, 3, q.shape), 0, 255).round().astype(np.float32)))
    return o
groups = [("GOLDEN", [("GOLDEN", RG)] + shuf(RG, 5)), ("NODE", [("NODE", RN)] + shuf(RN, 6) + pieces(44, 43, ("NODE",), 6)), ("HARVEST", [("HARVEST", RH)] + shuf(RH, 6) + pieces(99, 74, ("HARVEST", "DEPTH"), 6) + planted(16))]
if SAT: groups = groups[2:]
Ds = np.concatenate([np.arange(50, 3000, 2), np.arange(3000, 12001, 4)]); Ds = np.concatenate([Ds, -Ds])
if QUICK: Ds = Ds[(np.abs(Ds) > 3060) & (np.abs(Ds) < 3090)]
def inv3(A):
    a, b, c, d, e, f = A[..., 0, 0], A[..., 0, 1], A[..., 0, 2], A[..., 1, 1], A[..., 1, 2], A[..., 2, 2]
    x, y, w = d * f - e * e, c * e - b * f, b * e - c * d; det = a * x + b * y + c * w
    return torch.stack([torch.stack([x, y, w], -1), torch.stack([y, a * f - c * c, b * c - a * e], -1), torch.stack([w, b * c - a * e, a * d - b * b], -1)], -2) / det[..., None, None]
R = {}; out = []
for gname, T in groups:
    t0 = time.time(); h, w = T[0][1].shape[:2]; K = len(T); rows = np.arange(0, h, 2 if h > 60 else 1); half = [np.nonzero(rows < h // 2)[0], np.nonzero(rows >= h // 2)[0]]
    M = torch.tensor(np.stack([a.mean(1)[rows] for _, a in T]), device=dev).float()                                    # K, rows, 3
    pre = []
    for q in half:
        m = M[:, q] - 128; mc = m - m.mean(1, keepdim=True); pre.append((rows[q], rows[q].mean(), mc.permute(0, 2, 1).reshape(3 * K, len(q)), (mc ** 2).sum(1), m.permute(0, 2, 1).reshape(3 * K, len(q)), (m ** 2).sum((1, 2))))      # targets x channels, rows
    best = {}                                                                                                        # value and place of the row at the half's middle, for each step
    for win, g, sid in grids:
        N = len(g); gc = (g - 128).T.contiguous(); val = torch.full((len(Ds), 2, 2, K), -1e9, device=dev); pos = torch.zeros((len(Ds), 2, 2, K), dtype=torch.double, device=dev)
        for i, d in enumerate(Ds):
            for hi_, (rq, mid, mc, mv, m, m2) in enumerate(pre):
                o = np.round((rq - mid) * d / 24).astype(int); all_ = (np.array([0, h - 1]) - mid) * d / 24; lo, hi = int(np.ceil(-all_.min())) + 1, int(N - all_.max()) - 1
                if hi <= lo: continue
                t = torch.arange(lo, hi, 2, device=dev); t = t[sid[t + int(all_[0])] == sid[t + int(all_[1])]]
                if len(t) == 0: continue
                ot = torch.tensor(o, device=dev); R_ = len(o)
                for tt in t.split(400000):
                    X = gc[:, (ot[:, None] + tt[None]).reshape(-1)].reshape(3, R_, -1); sx = X.sum(1); xx = {(a, b): (X[a] * X[b]).sum(0) for a, b in ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2))}
                    cv = {k: v - sx[k[0]] * sx[k[1]] / R_ + (4. * R_ if k[0] == k[1] else 0) for k, v in xx.items()}
                    a, b, c, dd, e, f = (cv[k] for k in ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2))); x_, y_, w_ = dd * f - e * e, c * e - b * f, b * e - c * dd; det = a * x_ + b * y_ + c * w_
                    I = ((x_, y_, w_), (y_, a * f - c * c, b * c - a * e), (w_, b * c - a * e, a * dd - b * b)); cx = [mc @ X[j] for j in range(3)]                                       # each: targets x channels, places
                    ex = sum(cx[p_] * cx[q_] * I[p_][q_] for p_ in range(3) for q_ in range(3)) / det; r2 = (ex.reshape(K, 3, -1) / mv[:, :, None]).mean(1)
                    xm = sum((m.reshape(K, 3, R_)[:, j] @ X[j]) for j in range(3)); df = -((xx[0, 0] + xx[1, 1] + xx[2, 2])[None] - 2 * xm + m2[:, None]).clamp(0).div(3 * R_).sqrt()
                    for si, v in enumerate((df, r2)):
                        v, j = v.max(1); up = v > val[i, hi_, si]; val[i, hi_, si] = torch.where(up, v, val[i, hi_, si]); pos[i, hi_, si] = torch.where(up, tt[j].double() * 24 + ((h - 1) / 2 - mid) * float(d), pos[i, hi_, si])
        best[win] = (val.cpu().numpy(), pos.cpu().numpy()); print(gname, "window", win, "%.0f s" % (time.time() - t0), flush=True)
    # fine step
    ti = torch.arange(-72, 73, 6, device=dev).double(); di = torch.arange(-2, 2.01, .25, device=dev).double(); si_ = torch.arange(-8, 8.01, .25, device=dev).double(); si_ = si_[si_ != 0]
    tg, dg, sg = [q.reshape(-1) for q in torch.meshgrid(ti, di, si_, indexing="ij")]
    def look(t, D, s, r, c): return full[(t[:, None, None] + (r - (h - 1) / 2)[None, :, None] * D[:, None, None] + (c - (w - 1) / 2)[None, None] * s[:, None, None]).round().long().clamp(0, n - 1)]
    def fit(X, y):
        mu, my = X.mean(1, keepdim=True), y.mean(0, keepdim=True); xc, yc = X - mu, y - my; c = xc.transpose(1, 2) @ xc; c.diagonal(dim1=1, dim2=2).add_(4. * len(y)); B = inv3(c) @ (xc.transpose(1, 2) @ yc); return mu, my, B
    for k, (tn, a) in enumerate(T):
        A = torch.tensor(a, device=dev); res = {}
        for hf in (0, 1):
            for sc in (0, 1):
                cand = []
                for win, _, _ in grids:
                    v, p = best[win]; o = np.argsort(-v[:, hf, sc, k])[:1500]; cand += [(v[j, hf, sc, k], p[j, hf, sc, k], Ds[j]) for j in o if v[j, hf, sc, k] > -1e8]
                cand.sort(key=lambda q: -q[0]); seen, keep = set(), []
                for v, p, d in cand:
                    key = (round(p / 200), round(d / 3))
                    if key not in seen: seen.add(key); keep.append((v, p, d))
                    if len(keep) == 200: break
                rr = torch.arange(0, h // 2, 3, device=dev) if hf == 0 else torch.arange(h // 2, h, 3, device=dev); cc = torch.arange(0, w, 5, device=dev); y = A[rr][:, cc].reshape(-1, 3); fine = []
                for v, p, d in keep:
                    t = tg + float(p) - ((h // 2 - 1) / 2 + (0 if hf == 0 else h - h // 2) - (h - 1) / 2) * dg; X = look(t, dg + float(d), sg, rr, cc).reshape(len(t), -1, 3)
                    if sc == 0: q = -(X - y[None]).abs().mean((1, 2))
                    else:
                        mu, my, B = fit(X, y); q = 1 - (((X - mu) @ B + my - y[None]) ** 2).mean(1).div(y.var(0, unbiased=False)).mean(1)
                    j = int(q.argmax()); fine.append((float(q[j]), float(t[j]), float(dg[j] + d), float(sg[j])))
                fine.sort(reverse=True); pol = []
                rr = torch.arange(0, h // 2, device=dev) if hf == 0 else torch.arange(h // 2, h, device=dev); cc = torch.arange(0, w, 2, device=dev); y = A[rr][:, cc].reshape(-1, 3)
                for q0, t1, D1, s1 in fine[:5]:                                                                       # every row, in finer steps, for the best five
                    for u, e, x in ((torch.arange(-12, 13, 2.), torch.arange(-1, 1.01, .1), torch.arange(-.5, .51, .125)), (torch.arange(-3, 4, 1.), torch.arange(-.1, .11, .02), torch.arange(-.12, .13, .03))):
                        g3 = [v.reshape(-1).to(dev).double() for v in torch.meshgrid(u, e, x, indexing="ij")]; q = []
                        for j0 in range(0, len(g3[0]), 500):
                            X = look(t1 + g3[0][j0:j0 + 500], D1 + g3[1][j0:j0 + 500], s1 + g3[2][j0:j0 + 500], rr, cc).reshape(-1, len(y), 3)
                            if sc == 0: q.append(-(X - y[None]).abs().mean((1, 2)))
                            else: mu, my, B = fit(X, y); q.append(1 - (((X - mu) @ B + my - y[None]) ** 2).mean(1).div(y.var(0, unbiased=False)).mean(1))
                        q = torch.cat(q); q[(s1 + g3[2]).abs() < .45] = -1e9; j = int(q.argmax()); q0, t1, D1, s1 = float(q[j]), t1 + float(g3[0][j]), D1 + float(g3[1][j]), s1 + float(g3[2][j])
                    pol.append((q0, t1, D1, s1))
                pol.sort(reverse=True); f0 = pol[0]; t, D, s = [torch.tensor([u], device=dev, dtype=torch.float64) for u in f0[1:]]
                X = look(t, D, s, torch.arange(h, device=dev), torch.arange(w, device=dev))[0]; U = [slice(0, h // 2), slice(h // 2, h)]; use, held = U[hf], U[1 - hf]
                dif = [float((X[u] - A[u]).abs().mean()) for u in (use, held)]
                mu, my, B = fit(X[use].reshape(1, -1, 3), A[use].reshape(-1, 3)); P = ((X.reshape(1, -1, 3) - mu) @ B + my)[0].reshape(h, w, 3)
                r2 = [float((1 - ((P[u] - A[u]) ** 2).mean((0, 1)) / A[u].reshape(-1, 3).var(0, unbiased=False)).mean()) for u in (use, held)]
                pd, ad = P[held] - P[held].mean(1, keepdim=True), A[held] - A[held].mean(1, keepdim=True); det = float((pd * ad).sum() / ((pd ** 2).sum() * (ad ** 2).sum()).sqrt().clamp(1e-6))
                res[(hf, sc)] = dict(place=where(f0[1]), t=f0[1], D=f0[2], s=f0[3], dif=dif, r2=r2, det=det)
        for sc, nm in ((0, "unaltered"), (1, "altered")):
            a_, b_ = res[(0, sc)], res[(1, sc)]; same = abs(a_["t"] - b_["t"]) <= max(4 * abs(a_["s"]), 8) and abs(a_["D"] - b_["D"]) <= .4
            good = [(q["dif"][1] <= 6) if sc == 0 else (q["r2"][1] >= .9 and q["det"] >= .3) for q in (a_, b_)]; hit = "HIT" if same and all(good) else "one half only" if any(good) else "-"
            line = [gname, tn.split("|")[0], nm, hit] + [("%s %d step %.1f col %.2f | difference %.1f held out %.1f | R2 %.3f held out %.3f | detail %.2f" % (q["place"][0], q["place"][1], q["D"], q["s"], *q["dif"], *q["r2"], q["det"])) for q in (a_, b_)]
            if "|" in tn: tt, dd, ss = map(float, tn.split("|")[1:]); mid = tt + (h - 1) / 2 * dd + (w - 1) / 2 * ss; line.append("true place " + ("yes" if any(abs(q["t"] - mid) < max(60, 6 * abs(ss)) and abs(q["D"] - dd) < 1.5 for q in (a_, b_)) else "no"))
            print(" || ".join(line), flush=True); out.append(line)
    print(gname, "done %.0f s" % (time.time() - t0), "most memory %.2f GB" % (torch.cuda.max_memory_allocated() / 1e9), flush=True)
json.dump(out, open(SC + ("/lists-sat.json" if SAT else "/lists.json"), "w"))
