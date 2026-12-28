"""T6: other unaltered windows. Blocks of 16 x 16 of every picture, plain and at each of the four pixel positions, against every other picture and the lists. Marks in CHECKS.txt.
   nice python3 -B analysis/flags/windows.py > analysis/flags/windows.txt"""
import sys, glob, re, time
import numpy as np, torch
sys.path.insert(0, "analysis/flags"); from rects import H, G, z
dev = "cuda"; torch.set_grad_enabled(False); C = "viewer/composites/"; rd = lambda p: np.fromfile(p, np.uint8).reshape(-1, 3); num = lambda p: int(re.search(r"-(\d+)b?\.rgb", p)[1])
ser = lambda s: np.concatenate([rd(p) for p in sorted(glob.glob(C + f"series/{s}-*.rgb"), key=num)]); wide = lambda a, w: a[:len(a) // w * w].reshape(-1, w, 3).astype(np.float32)
P = {n: z[n].astype(np.float32) for n in z.files if not re.match(r"(GOLDEN|HARVEST|JALV|FOND)", n)}
P["GOLDEN"] = G; P["HARVEST"] = H; P["JALVINSACH"] = wide(rd(C + "one-offs/jalvinsach.rgb"), 500); P["REDLOC"] = wide(rd(C + "one-offs/redloc.rgb"), 90)
d = ser("dual"); L = {"DUAL 769": wide(d[np.minimum(np.arange(769 * 769) * 2 + 1, len(d) - 1)], 769)}
for s, ws in (("locus", (886, 887, 1024)), ("breadth", (888, 1376)), ("fend", (297, 1000)), ("slim", (147, 360)), ("fond", (200,))):
    a = ser(s)
    for w in ws: L[f"{s.upper()} {w}"] = wide(a, w)
for p, ws in (("one-offs/stem", (1000,)), ("one-offs/cullet", (722, 960, 1152)), ("clips/point", (505, 506)), ("one-offs/diagonal", (210,)), ("series/moth-0", (297,))):
    for w in ws: L[f"{p.split('/')[1].upper()} {w}"] = wide(rd(C + p + ".rgb"), w)
P["FOND"] = L.pop("FOND 200")
B, info = [], []
for n, a in P.items():
    for ph in ("plain", (0, 0), (0, 1), (1, 0), (1, 1)):
        q = a if ph == "plain" else a[ph[0]::2, ph[1]::2]; h, w = q.shape[0] // 16, q.shape[1] // 16
        if not h or not w: continue
        b = q[:h * 16, :w * 16].reshape(h, 16, w, 16, 3).transpose(0, 2, 1, 3, 4).reshape(-1, 16, 16, 3); ok = (b >= 0).all((1, 2, 3)) & (b.reshape(len(b), -1, 3).std(1).mean(1) >= 8)
        for i in np.nonzero(ok)[0]: B.append(b[i]); info.append((n, "plain" if ph == "plain" else f"row +{ph[0]} column +{ph[1]}", i // w * 16, i % w * 16))
B = torch.tensor(np.stack(B)); nb = len(B); F = B.reshape(nb, 4, 4, 4, 4, 3).mean((2, 4)).reshape(nb, 48).to(dev); F2 = (F ** 2).sum(1); print("blocks", nb, "sources", len(P) + len(L), flush=True)
sc = B.reshape(nb, -1, 3).std(1).mean(1); own = np.array([i[0] for i in info]); places = 0; found = []; t0 = time.time()
for sn, a in {**P, **L}.items():
    for flip in (0, 1):
        S = torch.tensor(a[:, ::-1].copy() if flip else a, device=dev); bad = (S < 0).any(2)
        for st in (1, 2):
            Hh, Ww = S.shape[0] - 15 * st, S.shape[1] - 15 * st
            if Hh <= 0 or Ww <= 0: continue
            best = torch.full((nb,), 1e9, device=dev); at = torch.zeros(nb, dtype=torch.long, device=dev); chunk = max(1, 400000 // Ww)
            for y0 in range(0, Hh, chunk):
                y1 = min(Hh, y0 + chunk); s = S[y0:y1 + 15 * st].permute(2, 0, 1)[None]; m = torch.nn.functional.conv2d(s.transpose(0, 1), torch.ones(1, 1, 4, 4, device=dev) / 16, dilation=st)[:, 0]      # 3, rows, columns
                f = torch.cat([m[:, 4 * i * st:4 * i * st + y1 - y0, 4 * j * st:4 * j * st + Ww] for i in range(4) for j in range(4)]).reshape(48, -1); f2 = (f ** 2).sum(0)
                for b0 in range(0, nb, 8000 if f.shape[1] < 50000 else 500):
                    e = b0 + (8000 if f.shape[1] < 50000 else 500); v, i = (F2[b0:e, None] + f2[None] - 2 * F[b0:e] @ f).min(1); up = v < best[b0:e]; best[b0:e] = torch.where(up, v, best[b0:e]); at[b0:e] = torch.where(up, i + y0 * Ww, at[b0:e])
            places += Hh * Ww; q = torch.nonzero((best / 48 <= 25)).flatten().cpu().numpy(); q = q[own[q] != sn]; hits = {}
            for part in np.array_split(q, len(q) // 2000 + 1) if len(q) else ():
                kk = torch.tensor(part, device=dev); y, x = at[kk] // Ww, at[kk] % Ww; ii = torch.arange(16, device=dev) * st
                w_ = S[(y[:, None] + ii)[:, :, None], (x[:, None] + ii)[:, None, :]]; b = B[part].to(dev); df = (w_ - b).abs().mean((1, 2, 3)); u, v = (w_ - w_.mean((1, 2), keepdim=True)).flatten(1), (b - b.mean((1, 2), keepdim=True)).flatten(1)
                r = (u * v).sum(1) / (u.norm(dim=1) * v.norm(dim=1) + 1e-6); ok = (df <= 6) & (r >= .95) & (w_ >= 0).flatten(1).all(1)
                for k, y_, x_, d_, r_, o_ in zip(part, y.tolist(), x.tolist(), df.tolist(), r.tolist(), ok.tolist()):
                    if o_: n, ph, by, bx = info[k]; hits.setdefault((n, ph), []).append((y_ - st * by, x_ - st * bx, d_, r_, by, bx))
            for (n, ph), g in hits.items():
                big = max(([o for o in g if abs(o[0] - c[0]) <= 1 and abs(o[1] - c[1]) <= 6] for c in g), key=len)
                found.append((len(big), n, ph, sn, st, flip, np.median([o[0] for o in big]), np.median([o[1] for o in big]), np.mean([o[2] for o in big]), np.mean([o[3] for o in big]), min(o[4] for o in big), max(o[4] for o in big) + 16, min(o[5] for o in big), max(o[5] for o in big) + 16))
    del S
    print(sn, "%.0f s" % (time.time() - t0), file=sys.stderr, flush=True)
found.sort(reverse=True); print("places", places, "x blocks", nb); print("blocks at one shift | picture, position | source, step, flipped | row and column shift | difference | likeness | block rows, columns (closed up)")
for f in found: print(("HIT " if f[0] >= 3 else "    ") + "%d | %s, %s | %s, step %d, %s | %d %d | %.1f | %.3f | %d-%d, %d-%d" % (f[0], f[1], f[2], f[3], f[4], "flipped" if f[5] else "as it is", *f[6:10], *f[10:]))
print("most memory %.2f GB" % (torch.cuda.max_memory_allocated() / 1e9))
