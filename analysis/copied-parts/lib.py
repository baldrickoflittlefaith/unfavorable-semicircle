"""Shared parts.   Run from the project folder: OMP_NUM_THREADS=1 nice PY -B analysis/copied-parts/NAME.py   (PY = python3 with numpy, scipy, Pillow, torch)"""
import sys, numpy as np, torch
from scipy.ndimage import gaussian_filter
TOL = [1.0001]      # pixels; [0] is changed by the searches at all angles
OUT = "analysis/copied-parts/"; torch.set_num_threads(1)
DEV = "cuda" if torch.cuda.is_available() else "cpu"
if DEV == "cuda":      # shared graphics card: wait for room
    import time
    while torch.cuda.mem_get_info()[0] < 25e8: time.sleep(5)
if DEV == "cuda": torch.cuda.set_per_process_memory_fraction(.15)
ALL16 = [(m, a) for m in (0, 1) for a in range(0, 360, 45)]; ALL144 = [(m, a) for m in (0, 1) for a in range(0, 360, 5)]
def smooth(x, w, s): return gaussian_filter(x * w, s, mode="wrap") / np.maximum(gaussian_filter(w, s, mode="wrap"), 1e-3)
def raw(a):
    "colours (NaN = never shown) -> brightness, shown, dotted?"
    ok = np.isfinite(a).all(2); f = np.where(ok, np.nan_to_num(a).max(2), 0); return f, ok, bool((f[ok] <= 30).mean() >= .25)
def feature(f, ok, dotted):
    x = (f > 30).astype(np.float32) if dotted else f.astype(np.float32); w = ok.astype(np.float32); return (smooth(x, w, 1) - smooth(x, w, 10)).astype(np.float32)
def matrix(m, a):
    "turns (row, column) by a degrees; m: columns mirrored first"
    t = np.deg2rad(a); c, s = np.cos(t), np.sin(t); return np.array([[c, -s], [s, c]]) @ np.diag([1, -1 if m else 1])
def grid(h, w, B, ST): return [(r, c) for r in range(0, h - B + 1, ST) for c in range(0, w - B + 1, ST)]
def box(S, B):
    "sum over the block that starts at each place, edges joined"
    k = torch.zeros_like(S); k[:B, :B] = 1; return torch.fft.irfft2(torch.fft.rfft2(S) * torch.conj(torch.fft.rfft2(k)), S.shape)
def spread(S, B): return torch.sqrt(torch.clamp(box(S * S, B) - box(S, B)**2 / B**2, min=0))
def templates(S, blocks, B, pos):
    "content of the blocks as it looks after the position is applied: n x B x B"
    h, w = S.shape; q = torch.arange(B, device=S.device, dtype=torch.float32) - (B - 1) / 2; y, x = torch.meshgrid(q, q, indexing="ij")
    M = torch.tensor(np.linalg.inv(matrix(*pos)), dtype=torch.float32, device=S.device); b = torch.tensor(blocks, dtype=torch.float32, device=S.device) + (B - 1) / 2
    r = b[:, 0, None, None] + M[0, 0] * y + M[0, 1] * x; c = b[:, 1, None, None] + M[1, 0] * y + M[1, 1] * x
    r, c = torch.round(r * 1024) / 1024, torch.round(c * 1024) / 1024; r0, c0 = torch.floor(r), torch.floor(c); fr, fc = r - r0, c - c0; g = lambda i, j: S[(r0.long() + i) % h, (c0.long() + j) % w]
    return (1 - fr) * ((1 - fc) * g(0, 0) + fc * g(0, 1)) + fr * ((1 - fc) * g(1, 0) + fc * g(1, 1))
def usable(f, ok, dotted, B, ST):
    "blocks judged, and how many were left out and why"
    S = torch.tensor(feature(f, ok, dotted), device=DEV); h, w = f.shape; G = grid(h, w, B, ST); sd = spread(S, B).cpu().numpy(); med = np.median([sd[g] for g in G]) if G else 0; keep = []; out = dict(notshown=0, flat=0, even=0)
    for r, c in G:
        o = ok[r:r + B, c:c + B]; z = f[r:r + B, c:c + B][o] > 30
        if o.mean() < .4: out["notshown"] += 1
        elif (dotted and not .03 <= z.mean() <= .97) or sd[r, c] < med / 4: out["flat"] += 1
        else: keep.append((r, c))
    if keep:
        k = torch.arange(-24, 25, device=DEV); far = torch.maximum(k.abs()[:, None], k.abs()[None]) >= 4; good = []
        for z, b in ncc(S, S, keep, B, (0, 0), med / 4):
            for i, (r, c) in enumerate(b): good.append(float(z[i][(r + k) % h][:, (c + k) % w][far].max()) < .8)
        out["even"] = len(good) - sum(good); keep = [b for b, g in zip(keep, good) if g]
    return S, keep, med, out
def ncc(S, T, blocks, B, pos, floor, mask=None):
    "yields correlation maps (batch x H x W) over the places (upper left corner) of T"
    H, W = T.shape; n = max(1, int(24e6 / (H * W * (3 if mask is not None else 1)))); fT = torch.fft.rfft2(T)
    if mask is None: sd = torch.clamp(spread(T, B), min=float(max(floor, 1e-6)))
    else: fw = torch.fft.rfft2(mask); fwT = torch.fft.rfft2(mask * T); N = box(mask, B); sT = box(mask * T, B); vT = torch.clamp(box(mask * T * T, B) - sT**2 / torch.clamp(N, min=1), min=0)
    for i in range(0, len(blocks), n):
        b = blocks[i:i + n]; t = templates(S, b, B, pos); t = t - t.mean((1, 2), keepdim=True); F = torch.conj(torch.fft.rfft2(t, (H, W)))
        if mask is None: yield torch.fft.irfft2(F * fT, (H, W)) / sd / torch.clamp(t.flatten(1).norm(dim=1), min=1e-6)[:, None, None], b
        else:
            st = torch.fft.irfft2(F * fw, (H, W)); stt = torch.fft.irfft2(torch.conj(torch.fft.rfft2(t * t, (H, W))) * fw, (H, W)); num = torch.fft.irfft2(F * fwT, (H, W)) - sT * st / torch.clamp(N, min=1)
            z = num / torch.sqrt(torch.clamp(vT, min=float(floor)**2) * torch.clamp(stt - st**2 / torch.clamp(N, min=1), min=1e-6 + 0 * vT) ); z[:, N < .3 * B * B] = -1; yield z, b
def places(S, T, blocks, B, pos, floor, own=True, mask=None):
    "best place of each block: likeness, row, column (upper left corner)"
    H, W = T.shape; y = torch.arange(H, device=T.device); x = torch.arange(W, device=T.device); R = []
    for z, b in ncc(S, T, blocks, B, pos, floor, mask):
        if own:
            q = torch.tensor(b, device=T.device); dy = (y[None] - q[:, :1]) % H; dy = torch.minimum(dy, H - dy) < B; dx = (x[None] - q[:, 1:]) % W; dx = torch.minimum(dx, W - dx) < B; z = z.masked_fill(dy[:, :, None] & dx[:, None], -1)
        v, k = z.flatten(1).max(1); R.append(torch.stack([v, (k // W).float(), (k % W).float()], 1).cpu().numpy())
    return np.concatenate(R)
def moves(P, blocks, B, pos, shape):
    c = np.array(blocks) + (B - 1) / 2; return (P[:, 1:] + (B - 1) / 2 - c @ matrix(*pos).T) % np.array(shape)
def group(t, blocks, ST, shape):
    "largest set of touching blocks whose moves lie within 1 pixel of one of them: (indices, move)"
    if len(t) == 0: return [], None
    H = np.array(shape); d = abs((t[:, None] - t[None] + H / 2) % H - H / 2).max(2) <= TOL[0]; best = [0]; where = {b: i for i, b in enumerate(blocks)}
    for s in np.argsort(-d.sum(1), kind="stable"):
        if d[s].sum() <= len(best): break
        seen = {s}; todo = [s]
        while todo:
            r, c = blocks[todo.pop()]
            for y in (-ST, 0, ST):
                for x in (-ST, 0, ST):
                    j = where.get((r + y, c + x))
                    if j is not None and j not in seen and d[s, j]: seen.add(j); todo.append(j)
        if len(seen) > len(best): best = sorted(seen)
    a = t[best[0]]; return best, (a + np.median((t[best] - a + H / 2) % H - H / 2, 0)) % H
def search(S, T, blocks, B, ST, floor, positions=ALL16, own=True, mask=None):
    "per position: (agreeing, position, move, likeness, blocks)"
    out = []
    for p in positions:
        P = places(S, T, blocks, B, p, floor, own, mask); g, m = group(moves(P, blocks, B, p, T.shape), blocks, ST, T.shape); out.append((len(g), p, m, float(np.median(P[g, 0])) if g else 0, [blocks[i] for i in g]))
    return sorted(out, key=lambda x: (-x[0], -x[3]))
def cut(f, ok, rng, t=16, far=48):
    h, w = f.shape; g, o = f.copy(), ok.copy(); L = [(r, c) for r in range(0, h - t + 1, t) for c in range(0, w - t + 1, t)]; key = [(r // (far + t), c // (far + t)) for r, c in L]; oy, ox = rng.integers(0, 4, 2); key = [((r // t + oy) // 4, (c // t + ox) // 4) for r, c in L]
    for k in set(key):
        m = [L[i] for i in range(len(L)) if key[i] == k]
        for (r, c), j in zip(m, rng.permutation(len(m))):
            y, x = m[j]; q = rng.integers(8); z = lambda a: np.rot90(a[y:y + t, x:x + t][:, ::-1] if q > 3 else a[y:y + t, x:x + t], q % 4); g[r:r + t, c:c + t] = z(f); o[r:r + t, c:c + t] = z(ok)
    return g, o
def stretched(f, ok, rng):
    h, w = f.shape; e = 1 + rng.uniform(.1, .2); s = (e, 1 / e) if rng.integers(2) else (1 / e, e); r = (np.arange(h) / s[0]).astype(int) % h; c = (np.arange(w) / s[1]).astype(int) % w; d = rng.integers(0, (h, w)); q = lambda a: np.roll(a[r][:, c], tuple(d), (0, 1)); return q(f), q(ok)
def altered(f, ok, dotted, n, seed=1):
    "the first half cut, the second half stretched"
    rng = np.random.default_rng(seed)
    for i in range(n): yield torch.tensor(feature(*(cut if i < n // 2 else stretched)(f, ok, rng), dotted), device=DEV)
def sizes(shape): return [(48, 24, 5)] if shape[0] * shape[1] > 5e5 else [(32, 8, 20)] if min(shape) < 200 else [(48, 24, 5), (32, 16, 5)]
