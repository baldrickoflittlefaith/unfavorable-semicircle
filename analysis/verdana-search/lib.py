"""Finds and reads lines drawn in Verdana with nothing known about the words. See CHECKS.txt. Run from the project folder; needs FONT (path of Verdana.TTF) and WORK (scratch folder) in the environment."""
import os, re, sys, math, numpy as np, torch, torch.nn.functional as F
from functools import lru_cache
from collections import Counter
from PIL import Image, ImageDraw, ImageFont
torch.set_grad_enabled(False); dev = "cuda"; torch.cuda.set_per_process_memory_fraction(.17); torch.set_num_threads(1)
FONT, WORK = os.environ["FONT"], os.environ["WORK"]; HERE = "analysis/verdana-search/"; FOOT, BIG, LIMIT = 16, 32, 2
ABC = " abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.,'-:;!?"; A = len(ABC); IX = {c: i for i, c in enumerate(ABC)}; SIZES = range(3, 13)
# ---------------------------------------------------------------- drawing (as golden-line/ways3.py)
@lru_cache(None)
def face(s): return ImageFont.truetype(FONT, s, layout_engine=ImageFont.Layout.BASIC)
@lru_cache(None)
def letter(c, s):
    im = Image.new("L", (30 * BIG, 28 * BIG), 0); ImageDraw.Draw(im).text((8 * BIG, FOOT * BIG), c, 255, font=face(s * BIG), anchor="ls"); return np.asarray(im).astype(np.float32).reshape(28, BIG, 30, BIG).mean((1, 3))
@lru_cache(None)
def step(c, s): return int(np.floor(s * face(2048).getlength(c) / 2048 + .5))
def wide(t, s): return sum(step(c, s) for c in t)
def line(t, s, pad=8):
    g = np.zeros((28, wide(t, s) + 2 * pad + 30), np.float32); u = pad - 8
    for c in t:
        if c != " ": g[:, u:u + 30] = np.minimum(255, g[:, u:u + 30] + letter(c, s))
        u += step(c, s)
    return g
def outline(a): q = np.pad(a, 1); return (q[:-2, 1:-1] | q[2:, 1:-1] | q[1:-1, :-2] | q[1:-1, 2:]) & ~a
def rows(s): return FOOT - math.ceil(.77 * s) - 2, FOOT + math.ceil(.21 * s) + 2
def drawing(t, s, style, pad=8):
    "the marks of a line, rows(s) high, from column -pad"
    if pad < 8: return drawing(t, s, style, 8)[:, 8 - pad:pad - 8]
    g = line(t, s, pad); m = outline(g > LIMIT).astype(np.float32) if style == "outline" else g / 255; a, b = rows(s); return m[a:b, :wide(t, s) + 2 * pad]
# ---------------------------------------------------------------- letter model
def corpus(): return {k: open(f"analysis/widths-and-delock/public/{k}.txt", encoding="utf-8", errors="ignore").read() for k in ("1342-0", "43-0", "59", "75", "93-0", "136")}
def clean(t): t = t.replace("’", "'").replace("‘", "'").replace("“", " ").replace("”", " ").replace("—", " - ").replace("_", " "); return re.sub(r"\s+", " ", re.sub(r"[^A-Za-z0-9.,'\-:;!? ]", " ", t))
def model():
    p = WORK + "/lm3.npy"
    if os.path.exists(p): return np.load(p)
    C = corpus(); t = " ".join(clean(v) for k, v in C.items() if k != "136").lower(); t = t.replace("there is always more", " "); f = " abcdefghijklmnopqrstuvwxyz0123456789.,'-:;!?"; n = len(f); ix = {c: i for i, c in enumerate(f)}; a = np.array([ix[c] for c in t]); u = np.bincount(a, minlength=n) + 20.; u /= u.sum()
    b = np.bincount(a[:-1] * n + a[1:], minlength=n * n).reshape(n, n).astype(float); b = (b + 30 * u) / (b.sum(1, keepdims=True) + 30); c = np.bincount((a[:-2] * n + a[1:-1]) * n + a[2:], minlength=n ** 3).reshape(n, n, n).astype(float); c = (c + 15 * b[None]) / (c.sum(2, keepdims=True) + 15)
    low = np.array([ix[x.lower()] for x in ABC]); kind = np.array([0 if x == " " else 1 if x.islower() else 2 if x.isupper() else 3 for x in ABC])
    K = np.zeros((A, A))                                              # capitals: after a gap 1 word in 8 begins with one, then the word goes on small (1/2) or large (1/2)
    for i in range(A):
        for j in range(A):
            if kind[j] == 1: K[i, j] = {1: 0, 0: -.13, 2: -.7, 3: -.13}[kind[i]]
            if kind[j] == 2: K[i, j] = {1: -9, 0: -2.1, 2: -.7, 3: -2.1}[kind[i]]
    L3 = np.log(c)[np.ix_(low, low, low)] + K[None]; L2 = np.log(b)[np.ix_(low, low)] + K; np.save(p, np.concatenate([L2[None], L3]).astype(np.float32)); return np.load(p)
LM = model(); L2, L3 = LM[0], LM[1:]
WORDS = Counter(re.findall(r"[a-z]{3,}", " ".join(clean(v) for v in corpus().values()).lower())); WORDS = {w for w, n in WORDS.items() if n >= 3}
def share(t):
    "share of the letters that stand in English words of 3 letters or more"
    w = re.findall(r"[a-z]+", t.lower()); return sum(len(x) for x in w if x in WORDS) / max(1, sum(map(len, w)))
def letters(t): return sum(len(x) for x in re.findall(r"[a-z]+", t.lower()) if x in WORDS)
def edit(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]
def right(read, true):
    "share of the characters right, capitals and small counted alike, spaces at the ends dropped; the best stretch of the reading is taken"
    r, t = read.lower().strip(), true.lower().strip(); p = [0] * (len(r) + 1)                 # free start and end in the reading
    for i, x in enumerate(t, 1):
        q = [i]
        for j, y in enumerate(r, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return max(0., 1 - min(p) / len(t))
# ---------------------------------------------------------------- tables for one size and style
class Table: pass
@lru_cache(None)
def table(s, style, amp=1.2):
    T = Table(); a, b = rows(s); H = b - a; L = np.array([[step(x, s) - step(x, s) // 2 + step(y, s) // 2 for y in ABC] for x in ABC]); T.M = int(L.max()); pat = {bytes(H * 4): 0}; P = np.zeros((A * A, T.M), int); w = Counter()
    uni = np.ones(A) / A
    for _ in range(50): uni = uni @ (np.exp(L2) / np.exp(L2).sum(1, keepdims=True))
    f = uni[:, None] * np.exp(L2)
    for i, x in enumerate(ABC):
        for j, y in enumerate(ABC):
            m = drawing(x + y, s, style)[:, 8 + step(x, s) // 2:][:, :L[i, j]]
            for k in range(L[i, j]): c = m[:, k].astype(np.float32); P[i * A + j, k] = q = pat.setdefault(c.tobytes(), len(pat)); w[q] += f[i, j]
    U = np.stack([np.frombuffer(k, np.float32) for k in pat]); W = np.array([w[i] for i in range(len(U))]); W /= W.sum(); mean = W @ U; D = U - mean; D[:, mean < 1e-6] = 0
    T.H, T.L, T.top = H, torch.tensor(L.ravel(), device=dev), a; T.P = torch.tensor(P, device=dev); T.mask = (torch.arange(T.M, device=dev)[None] < T.L[:, None]).float(); T.amp = amp
    pack = lambda D: torch.tensor(np.concatenate([amp * D, -amp * amp * D * D / 2], 1), device=dev, dtype=torch.float32)
    T.U = pack(D); T.D = torch.tensor(D, device=dev); T.mean = mean
    if len(U) <= 48: C, V = D, W
    else:                                                             # 48 kinds of columns
        g = np.random.default_rng(1); C = D[np.argsort(-W)[:48]].copy()
        for _ in range(15):
            q = ((D[:, None] - C[None]) ** 2).sum(2).argmin(1); V = np.bincount(q, W, 48)
            for k in range(48):
                if V[k] > 0: C[k] = (W[q == k] @ D[q == k]) / V[k]
    T.K = pack(C); T.logw = torch.tensor(np.log(np.maximum(V, 1e-9)), device=dev, dtype=torch.float32); return T
# ---------------------------------------------------------------- pictures
VIEWS = ("red", "green", "blue", "highest", "lowest", "grey only")
def views(a):
    "a: h x w x 3 (NaN = not shown) -> name -> h x w"
    t = torch.as_tensor(np.asarray(a, np.float32), device=dev); hi, lo = t.max(2)[0], t.min(2)[0]; out = {"red": t[..., 0], "green": t[..., 1], "blue": t[..., 2], "highest": hi, "lowest": lo}
    if float((hi - lo).nan_to_num().max()) < 2: return {"highest": hi}
    g = torch.where(hi - lo < 16, hi, torch.nan); n = float(torch.isfinite(g).float().mean() / torch.isfinite(hi).float().mean())
    if .1 < n < .97: out["grey only"] = g
    return out
def turn(a, r): a = torch.rot90(a, r % 4, (-2, -1)); return a.flip(-1) if r > 3 else a
def back(r, y0, x0, y1, x1, h, w):
    H, V = (h, w) if r % 2 == 0 else (w, h)
    if r > 3: x0, x1 = V - x1, V - x0
    for _ in range(r % 4): y0, x0, y1, x1, H, V = x0, H - y1, x1, H - y0, V, H
    return int(y0), int(x0), int(y1), int(x1)
def norm(v, dark=False):
    "h x w values -> (deviation from the row's local mean in units of the local spread, shown or not)"
    m = torch.isfinite(v); x = v.nan_to_num(); x = torch.log1p((255 - x if dark else x).clamp(min=0) / 8) * m; m = m.float()
    box = lambda t, a, b: F.avg_pool2d(t[None, None], (a, b), 1, (a // 2, b // 2), count_include_pad=False)[0, 0]
    n = box(m, 1, 61).clamp(min=1e-3); d = (x - box(x, 1, 61) / n) * m; sd = (box(d * d, 9, 61) / box(m, 9, 61).clamp(min=1e-3)).clamp(min=0).sqrt().clamp(min=.1); return (d / sd).clamp(-3, 3), m
WINS = (24, 48, 96, 192, 384)
def stage1(z, m, T, keep=3):
    "best places in each of n fields of one shape (n x h x w): list of (sum, number of the field, row of the strip's top, column, window)"
    E = 3; z = F.pad(z, (0, 0, E, E)); m = F.pad(m, (0, 0, E, E)); b, h, w = z.shape; N = h - T.H + 1
    if N < 1 or w < 24: return []
    S = []; c = max(1, int(1.5e6 // w)); K = T.K.T.half(); lw = T.logw.half(); zu, mu = z.unfold(1, T.H, 1).reshape(b * N, w, T.H), m.unfold(1, T.H, 1).reshape(b * N, w, T.H)
    for y in range(0, b * N, c): e = (torch.cat([zu[y:y + c], mu[y:y + c]], 2).half() @ K).add_(lw); x = e.amax(2, keepdim=True); S.append(x[..., 0].float() + e.sub_(x).exp_().sum(2, dtype=torch.float32).log())
    c = F.pad(torch.cat(S).cumsum(1), (1, 0)); ww = [k for k in WINS if k <= w]
    if w not in ww and w < 384: ww.append(w)
    n = w - ww[0] + 1; B = torch.full((b * N, n), -1e9, device=dev); I = torch.zeros((b * N, n), dtype=torch.uint8, device=dev)
    for j, k in enumerate(ww): d = c[:, k:] - c[:, :-k]; p = B[:, :d.shape[1]]; g = d > p; p.copy_(torch.where(g, d, p)); I[:, :d.shape[1]].masked_fill_(g, j)
    B, I = B.reshape(b, N, n), I.reshape(b, N, n); W = torch.tensor(ww, device=dev); ry, rx = torch.arange(N, device=dev)[None], torch.arange(n, device=dev)[None]; out = []
    for _ in range(keep):
        v, i = B.flatten(1).max(1); y, x = i // n, i % n; k = W[I.flatten(1).gather(1, i[:, None])[:, 0].long()]; out.append(torch.stack([v, torch.arange(b, device=dev).float(), y.float() - E, x.float(), k.float()], 1))
        B.masked_fill_((((ry - y[:, None]).abs() <= 2)[:, :, None]) & (((rx > (x - k)[:, None]) & (rx < (x + k)[:, None]))[:, None, :]), -1e9)
    return [(q[0], *map(int, q[1:])) for q in torch.cat(out).tolist() if q[0] > -1e8]
def cut(z, m, T, y, x, k, room=12, W=None):
    "strip T.H high from row y, columns x-room to x+k+room, padded to W columns with nothing"
    E = 3; z = F.pad(z, (0, 0, E, E)); m = F.pad(m, (0, 0, E, E)); a, b = max(0, x - room), min(z.shape[1], x + k + room); p = lambda t: F.pad(t[y + E:y + E + T.H, a:b], (0, (W or b - a) - (b - a))); return p(z), p(m), a
def emission(Z, M, T):
    "strips n x H x X -> n x pairs x X: sum of the pair's columns laid from column x"
    n, H, X = Z.shape; C = torch.cat([Z, M], 1).transpose(1, 2) @ T.U.T; C[..., 0] = 0; C = F.pad(C, (0, 0, 0, T.M)); E = torch.zeros(n, X, A * A, device=dev)
    for k in range(T.M): E += C[:, k:k + X][:, :, T.P[:, k]] * T.mask[:, k]
    return E
BI = torch.tensor(L2, device=dev); TRI = torch.tensor(L3, device=dev)
def lay(Z, M, T, trace=False):
    "stage 2: best line, two-letter model. n x H x X -> sums (and texts with first and last column)"
    n, H, X = Z.shape; E = emission(Z, M, T) + BI.reshape(1, 1, -1); L = T.L.reshape(A, A); a = torch.arange(A, device=dev)[:, None].expand(A, A); O = T.M; S = torch.zeros(n, X + O + 1, A, device=dev); G = torch.zeros(n, X + O + 1, A, dtype=torch.int16, device=dev) if trace else None; S[:, :O] = 0
    E = F.pad(E, (0, 0, O, 1)).reshape(n, X + O + 1, A, A); cols = torch.arange(A, device=dev)[None].expand(A, A)
    for x in range(O, X + O + 1):
        p = x - L; v = S[:, p, a] + E[:, p, a, cols]; b, i = v.max(1); S[:, x] = b.clamp(min=0)
        if trace: G[:, x] = torch.where(b > 0, i, -1).short()
    q = S.flatten(1); best, at = q.max(1)
    if not trace: return best
    G = G.cpu().numpy(); L = L.cpu().numpy(); out = []
    for k in range(n):
        x, c = divmod(int(at[k]), A); t = []; e = x
        while x >= 0:
            t.append(ABC[c]); p = int(G[k, x, c]) if x >= O else -1
            if p < 0: break
            x, c = x - L[p, c], p
        out.append(("".join(t[::-1]), x - O, e - O))
    return best, out
def read(Z, M, T, trace=True, chunk=8):
    "the reader: three-letter model, state = the last two letters"
    if len(Z) > chunk: r = [read(Z[i:i + chunk], M[i:i + chunk], T, trace, chunk) for i in range(0, len(Z), chunk)]; return (torch.cat([q[0] for q in r]), sum([q[1] for q in r], [])) if trace else torch.cat(r)
    n, H, X = Z.shape; E = emission(Z, M, T); O = T.M; L = T.L.reshape(A, A); E = F.pad(E, (0, 0, O, 1)).reshape(n, X + O + 1, A, A); S = torch.zeros(n, X + O + 1, A, A, device=dev); G = torch.zeros(n, X + O + 1, A, A, dtype=torch.int8, device=dev) if trace else None
    b = torch.arange(A, device=dev)[:, None].expand(A, A); c = torch.arange(A, device=dev)[None].expand(A, A); U = torch.log_softmax(BI, 1)
    for x in range(O, X + O + 1):
        p = x - L; e = E[:, p, b, c]
        # S[n, p(b,c), a, b] for every pair b,c
        s = S.permute(0, 1, 3, 2)[:, p, b]                            # n x b x c x a
        v = s + TRI.permute(1, 2, 0)[None]; q, i = v.max(3); new = (BI[None] + e); old = q + e; g = old > new; S[:, x] = torch.where(g, old, new).clamp(min=0)
        if trace: G[:, x] = torch.where(S[:, x] <= 0, -2, torch.where(g, i, -1)).to(torch.int8)
    best, at = S.flatten(1).max(1)
    if not trace: return best
    G = G.cpu().numpy(); L = L.cpu().numpy(); out = []
    for k in range(n):
        x, r = divmod(int(at[k]), A * A); u, w = divmod(r, A); t = [ABC[w], ABC[u]]; e = x
        while x >= O and G[k, x, u, w] != -2:
            p = int(G[k, x, u, w]); x -= L[u, w]
            if p < 0: break
            t.append(ABC[p]); w, u = u, p
        else: t = t[:-1] if len(t) > 2 else t                         # the last one added lies before the line's beginning
        out.append(("".join(t[::-1]), x - O, e - O))
    return best, out
def period(Z, M):
    "one strip: the shift at which it repeats itself, and by how much it stands out from the other shifts"
    X = Z.shape[1]; r = []
    for d in range(16, X // 2 + 1): q = M[:, d:] * M[:, :-d]; r.append(float((Z[:, d:] * Z[:, :-d]).sum() / (q.sum() + 1).sqrt()))
    if len(r) < 24: return 0, 0.
    r = np.array(r); k = int(r.argmax()); o = np.delete(r, np.arange(max(0, k - 2), min(len(r), k + 3))); u = float((r[k] - np.median(o)) / (1.4826 * np.median(np.abs(o - np.median(o))) + 1e-6)); d = k + 16
    for j in range(2, 9):                                             # a whole part of the shift that is nearly as good is the true period
        if d % j == 0 and d // j >= 16 and r[d // j - 16] > .8 * r[k]: k2 = d // j; return k2, u
    return d, u
def fold(Z, M, d, times=3):
    X = Z.shape[1]; s = torch.zeros(Z.shape[0], d, device=dev); n = s.clone(); i = torch.arange(X, device=dev) % d; s.index_add_(1, i, Z * M); n.index_add_(1, i, M); z = s / n.clamp(min=1); m = (n > 0).float(); z = z / (((z * z).sum() / m.sum()).sqrt()); return z.repeat(1, times), m.repeat(1, times)
# ---------------------------------------------------------------- copies without writing
def tiles(t, g, th=4, tw=12, reach=4):
    "h x w x 3: tiles of 4 rows x 12 columns changed about, each within some 4 tiles"
    h, w = t.shape[:2]; oy, ox = int(torch.randint(th, (1,), generator=g, device=dev)), int(torch.randint(tw, (1,), generator=g, device=dev)); H, V = h // th, w // tw
    if H < 2 or V < 2: i = torch.randperm(w, generator=g, device=dev); return t[:, i]
    t = torch.roll(t, (oy, ox), (0, 1)); o = t.clone(); q = t[:H * th, :V * tw].reshape(H, th, V, tw, -1).transpose(1, 2).reshape(H * V, th, tw, -1)
    y, x = torch.meshgrid(torch.arange(H, device=dev), torch.arange(V, device=dev), indexing="ij"); key = ((y // (2 * reach)) * 100000 + (x // reach)).flatten() + torch.rand(H * V, generator=g, device=dev) * .999; a = key.argsort(); b = ((y // (2 * reach)) * 100000 + (x // reach)).flatten().argsort(stable=True)
    n = q.clone(); n[b] = q[a]; o[:H * th, :V * tw] = n.reshape(H, V, th, tw, -1).transpose(1, 2).reshape(H * th, V * tw, -1); return torch.roll(o, (-oy, -ox), (0, 1))
def scramble(t, g, B=32):
    "phases of every 32 x 32 block replaced, the block's own values put back by rank (drawn-letters/scan.py); places not shown take the mean of their neighbours first"
    a = t.permute(2, 0, 1); m = torch.isfinite(a); x = a.nan_to_num(); n = F.avg_pool2d(m.float(), 3, 1, 1); x = torch.where(m, x, F.avg_pool2d(x, 3, 1, 1) / n.clamp(min=.01)); h, w = x.shape[-2:]; H, V = -(-h // B) * B, -(-w // B) * B; x = F.pad(x[None], (0, V - w, 0, H - h), mode="replicate")[0]; b = x.reshape(3, H // B, B, V // B, B).permute(1, 3, 0, 2, 4); S = torch.fft.rfft2(b); v = b.flatten(3).sort(-1)[0]
    N = torch.fft.rfft2(torch.randn((*b.shape[:2], 1, B, B), device=dev, generator=g)); y = torch.fft.irfft2(S.abs() * N / N.abs().clamp(min=1e-9), s=(B, B)); k = y.flatten(3).argsort(-1).argsort(-1); y = v.gather(-1, k).reshape(b.shape).permute(2, 0, 3, 1, 4).reshape(3, H, V)[:, :h, :w].clone(); y[~m] = float("nan"); return y.permute(1, 2, 0)
# ---------------------------------------------------------------- whole search
STYLES = ("outline", "filled")
def search(a, turns=range(8), sizes=SIZES, styles=STYLES, keep=2, top=60, only=None):
    "all settings of one picture; stage 2 at the best `top` places of each size and style. -> list of dicts, best first"
    h, w = a.shape[:2]; V = views(a); R = []; G = {}
    if only: V = {k: v for k, v in V.items() if k in only}
    for r in turns:
        for n in V:
            for d in (False, True): G.setdefault(r % 2 if h != w else 0, []).append((n, r, d))
    per = max(1, int(1.2e6 // (h * w))); B = [g[i:i + per] for g in G.values() for i in range(0, len(g), per)]; Z = {}
    def field(i):
        if i in Z: return Z[i]
        q = [norm(turn(V[n], r), d) for n, r, d in B[i]]; q = torch.stack([x[0] for x in q]).half(), torch.stack([x[1] for x in q]).half()
        if h * w * len(V) * len(turns) * 2 < 6e7: Z[i] = q
        return q
    P = {(s, st): [] for s in sizes for st in styles if not (st == "filled" and s < 5)}
    for i in range(len(B)):
        z, m = field(i)
        for s, st in P: P[s, st] += [(q[0], i, *q[1:]) for q in stage1(z, m, table(s, st), keep)]
    U = {}
    for (s, st), c in P.items():
        T = table(s, st); c.sort(key=lambda q: -q[0])
        for q in c[:top]:
            n, r, d = B[q[1]][q[2]]; W = 48 if q[5] <= 48 else 192 if q[5] <= 192 else 384
            if h * w * len(V) * len(turns) * 2 < 6e7: z, m = field(q[1]); z, m = z[q[2]], m[q[2]]
            else:
                if (n, r, d) not in U:
                    if len(U) > 6: U.clear()
                    U[n, r, d] = norm(turn(V[n], r), d)
                z, m = U[n, r, d]
            R.append([s, st, W, q, n, r, d, *(t.float() for t in cut(z, m, T, *q[3:], W=W + 24)[:2])])
    out = []
    for key in dict.fromkeys((q[0], q[1], q[2]) for q in R):
        g = [q for q in R if tuple(q[:3]) == key]; T = table(*key[:2]); n = max(1, int(1.6e8 // (A * A * (key[2] + 24))))
        for i in range(0, len(g), n):
            p = g[i:i + n]; b = lay(torch.stack([q[7] for q in p]), torch.stack([q[8] for q in p]), T).tolist()
            for (s, st, W, q, n_, r, d, *_), S in zip(p, b): out.append(dict(S=S, first=q[0], view=n_, turn=r, dark=d, size=s, style=st, y=q[3], x=q[4], k=q[5], box=back(r, q[3], q[4], q[3] + T.H, q[4] + q[5], h, w)))
    return sorted(out, key=lambda q: -q["S"])
def strip(a, q, room=12):
    "the strip of a found place"
    t = views(a)[q["view"]]; z, m = norm(turn(t, q["turn"]), q["dark"]); T = table(q["size"], q["style"]); return (*cut(z, m, T, q["y"], q["x"], q["k"], room), T)
def reading(a, q, room=60):
    "reads the found place, wider by `room`; a line that repeats itself is folded first"
    Z, M, x0, T = strip(a, q, room); d, u = period(Z, M); b, t = read(Z[None], M[None], T); out = dict(S=float(b[0]), text=t[0][0], columns=(x0 + t[0][1], x0 + t[0][2]), period=0, stands=u, like=like(Z, M, T, q["size"], q["style"], t[0][0], t[0][1]))
    if u > 8:
        zf, mf = fold(Z, M, d); b, t = read(zf[None], mf[None], T); out.update(period=d, folded=t[0][0], Sfold=float(b[0]))
    return out
def like(Z, M, T, s, style, text, c0):
    "likeness of the strip and the drawing of a text whose first letter has its middle at column c0 of the strip; row means taken away, shown pixels only"
    d = torch.tensor(drawing(text, s, style, 8), device=dev); x = c0 - step(text[0], s) // 2 - 8; a, b = max(0, x), min(Z.shape[1], x + d.shape[1]); z, m, d = Z[:, a:b], M[:, a:b], d[:, a - x:b - x]; n = m.sum(1, keepdim=True).clamp(min=1); z = (z - (z * m).sum(1, keepdim=True) / n) * m; d = (d - (d * m).sum(1, keepdim=True) / n) * m; return float((z * d).sum() / ((z * z).sum() * (d * d).sum()).sqrt().clamp(min=1e-6))
