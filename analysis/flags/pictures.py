"""T3: the rectangles against every known picture (true row lengths), 8 turns, sizes 1/4 to 1, colours unaltered or changed. Marks in CHECKS.txt.
   nice python3 -B analysis/flags/pictures.py > analysis/flags/pictures.txt"""
import sys, time
import numpy as np, torch
sys.path.insert(0, "analysis/flags"); from rects import RH, RN, RG, z
import torch.nn.functional as Fn
dev = "cuda"; torch.set_grad_enabled(False); rng = np.random.default_rng(2)
Fs = np.exp(-np.arange(0, np.log(4), np.log(1.08)))
def resize(S, f): h, w = max(1, round(S.shape[1] * f)), max(1, round(S.shape[2] * f)); return Fn.interpolate(S[None], size=(h, w), mode="bilinear", align_corners=False, antialias=True)[0]
def turn(S, k): S = torch.rot90(S, k % 4, (1, 2)); return S.flip(2) if k >= 4 else S
P = {}
for n in z.files:
    a = z[n].astype(np.float32); m = a < 0
    for c in range(3): a[..., c][m[..., c]] = a[..., c][~m[..., c]].mean()
    P[n] = torch.tensor(a).permute(2, 0, 1)
T = [("HARVEST", RH, ("HARVEST", "DEPTH"), None), ("NODE", RN, ("NODE",), None), ("GOLDEN", RG, ("GOLDEN",), None)]
for n, a, b, _ in list(T): T += [(f"{n} shuffled {i}", a[rng.permutation(len(a))], b, None) for i in range(1)]
big = [n for n in P if min(P[n].shape[1:]) >= 200]
for i in range(8):
    n = big[rng.integers(len(big))]; k = int(rng.integers(8)); f = float(np.exp(rng.uniform(np.log(.4), 0))); S = resize(turn(P[n].to(dev), k), f)
    if min(S.shape[1] - 99, S.shape[2] - 74) <= 0: f = 1.; S = turn(P[n].to(dev), k)
    y, x = int(rng.integers(S.shape[1] - 99 + 1)), int(rng.integers(S.shape[2] - 74 + 1)); q = S[:, y:y + 99, x:x + 74].permute(1, 2, 0).cpu().numpy()
    if i % 2: q = q[..., [1, 2, 0]] * .6 + 60
    T.append((f"planted {n} turn {k} size {f:.2f}{' colours changed' if i % 2 else ''}", np.clip(q + rng.normal(0, 3, q.shape), 0, 255).round().astype(np.float32), (), (n, k, f, y, x)))
def inv3(A):
    a, b, c, d, e, f = A[..., 0, 0], A[..., 0, 1], A[..., 0, 2], A[..., 1, 1], A[..., 1, 2], A[..., 2, 2]; x, y, w = d * f - e * e, c * e - b * f, b * e - c * d; det = a * x + b * y + c * w
    return torch.stack([torch.stack([x, y, w], -1), torch.stack([y, a * f - c * c, b * c - a * e], -1), torch.stack([w, b * c - a * e, a * d - b * b], -1)], -2) / det[..., None, None]
def box(M, h, w): c = Fn.pad(M.double().cumsum(1).cumsum(2), (1, 0, 1, 0)); return c[:, h:, w:] - c[:, :-h, w:] - c[:, h:, :-w] + c[:, :-h, :-w]
best = {}; t0 = time.time(); places = 0
for n in P:
    for k in range(8):
        S0 = turn(P[n].to(dev), k)
        for f in Fs:
            S = resize(S0, f); SH, SW = S.shape[1:]
            if SH < 44 or SW < 43: continue
            FS = torch.fft.rfft2(S - 128); cache = {}
            for ti, (tn, a, ban, _) in enumerate(T):
                h, w = a.shape[:2]
                if any(b in n for b in ban) or SH < h or SW < w: continue
                hh = h // 2; oy, ox = SH - h + 1, SW - w + 1; places += oy * ox
                for hf, (r0, r1) in enumerate(((0, hh), (hh, h))):
                    m = r1 - r0; key = (m, w)
                    if key not in cache:
                        Sc = S - 128; s = box(Sc, m, w).float(); pr = box(torch.stack([Sc[i] * Sc[j] for i, j in ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2))]), m, w).float(); cache[key] = (s, pr)
                    s, pr = cache[key]; s, pr = s[:, r0:r0 + oy, :ox], pr[:, r0:r0 + oy, :ox]; N = m * w
                    y = torch.tensor(a[r0:r1], device=dev).permute(2, 0, 1) - 128; yc = y - y.mean((1, 2), keepdim=True); vy = (yc ** 2).sum((1, 2))
                    FY = torch.fft.rfft2(yc, s=(SH, SW)); cr = torch.fft.irfft2(FS[:, None] * FY.conj()[None], s=(SH, SW))[:, :, r0:r0 + oy, :ox]                # source channel, target channel
                    raw = (pr[[0, 3, 5]].sum(0) - 2 * ((cr[0, 0] + cr[1, 1] + cr[2, 2]) + (s * y.mean((1, 2))[:, None, None]).sum(0)) + (y ** 2).sum()).clamp(0).div(3 * N).sqrt()
                    cv = torch.stack([pr[0] - s[0] ** 2 / N + 4 * N, pr[1] - s[0] * s[1] / N, pr[2] - s[0] * s[2] / N, pr[3] - s[1] ** 2 / N + 4 * N, pr[4] - s[1] * s[2] / N, pr[5] - s[2] ** 2 / N + 4 * N])
                    A = torch.stack([torch.stack([cv[0], cv[1], cv[2]], -1), torch.stack([cv[1], cv[3], cv[4]], -1), torch.stack([cv[2], cv[4], cv[5]], -1)], -2); c = cr.permute(2, 3, 0, 1); r2 = ((inv3(A) @ c) * c).sum(2).div(vy).mean(-1); r2 = torch.where((cv[[0, 3, 5]].amax(0) < 29 * N) | (r2 > 1), torch.full_like(r2, -1.), r2)       # places flatter than 5 levels are left out: rounding errors
                    for sc, q in ((0, -raw), (1, r2)):
                        j = int(q.argmax()); v = float(q.flatten()[j])
                        if v > best.get((ti, hf, sc), (-1e9,))[0]: best[ti, hf, sc] = (v, n, k, float(f), j // ox, j % ox)
    print(n, "%.0f s" % (time.time() - t0), file=sys.stderr, flush=True)
print("places", places)
for ti, (tn, a, ban, tr) in enumerate(T):
    h, w = a.shape[:2]; A = torch.tensor(a, device=dev); hs = (slice(0, h // 2), slice(h // 2, h))
    for sc, nm in ((0, "unaltered"), (1, "altered")):
        o, line = [], []
        for hf in (0, 1):
            v, n, k, f, y, x = best[ti, hf, sc]; X = resize(turn(P[n].to(dev), k), f)[:, y:y + h, x:x + w].permute(1, 2, 0); u, e = hs[hf], hs[1 - hf]; mu, my = X[u].mean((0, 1)), A[u].mean((0, 1)); xc = (X[u] - mu).reshape(-1, 3)
            Bm = torch.linalg.solve(xc.T @ xc + 4 * len(xc) * torch.eye(3, device=dev), xc.T @ (A[u] - my).reshape(-1, 3)); Q = (X - mu) @ Bm + my; r2 = float((1 - ((Q[e] - A[e]) ** 2).mean((0, 1)) / A[e].reshape(-1, 3).var(0)).mean()); df = float((X[e] - A[e]).abs().mean())
            p, q = Q[e] - Q[e].mean(1, keepdim=True), A[e] - A[e].mean(1, keepdim=True); det = float((p * q).sum() / (p.norm() * q.norm() + 1e-6)); o.append((n, k, f, y, x, (df <= 6) if sc == 0 else (r2 >= .9 and det >= .3))); line.append("%s turn %d size %.2f at %d,%d | %.3f | held out: difference %.1f R2 %.3f detail %.2f" % (n, k, f, y, x, v, df, r2, det))
        same = o[0][:2] == o[1][:2] and abs(np.log(o[0][2] / o[1][2])) < .09 and abs(o[0][3] - o[1][3]) < 6 and abs(o[0][4] - o[1][4]) < 6; g = [q[5] for q in o]
        print(tn, "||", nm, "||", "HIT" if same and all(g) else "one half only" if any(g) else "-", "||", " || ".join(line), ("|| right picture: " + str([q[0] == tr[0] for q in o])) if tr else "")
print("most memory %.2f GB" % (torch.cuda.max_memory_allocated() / 1e9))
