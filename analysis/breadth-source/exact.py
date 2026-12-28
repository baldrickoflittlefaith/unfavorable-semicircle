"""Stage B: every candidate darkened, sharpened and compared pixel by pixel.   nice TORCH -B analysis/breadth-source/exact.py WORK > analysis/breadth-source/exact.txt   (after controls.py)
"exact.py WORK controls" runs the controls instead.   Leaves WORK/exact.npz: e = best score of every candidate for BREADTH and, for every fourth one, for a shifted copy; info = size, channel, darkening, way round, row, column."""
import sys, json, zlib; from coarse import *
H0 = torch.tensor(np.load("analysis/breadth-hidden/source-hues.npz")["H"].astype(np.int64), device=D); DARK = [1.098 ** -k for k in range(58)]; NC = 58
KER = -torch.ones(1, 1, 3, 3, device=D); KER[0, 0, 1, 1] = 9; ON = torch.tensor([[1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 1, 1], [0, 0, 1], [1, 0, 1], [0, 0, 0], [0, 0, 0]], device=D).float(); TAB = torch.tensor([6, 0, 2, 1, 4, 5, 3, 6], device=D)
def sharp(x):
    """x: n x rows x columns; first and last column left alone, edge rows repeated (as lowred.py)"""
    y = F.conv2d(F.pad(x[:, None], (1, 1, 1, 1), mode="replicate"), KER)[:, 0].clamp_(0, 255); y[..., 0], y[..., -1] = x[..., 0], x[..., -1]; return y
def sharp_list(x):
    """x: n x entries, neighbours 1 and 1,023 to 1,025 entries away"""
    s = 10 * x
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1): s = s - torch.roll(x, dy * 1024 + dx, -1)
    return s.clamp_(0, 255)
def classes(x):
    """3 x rows x columns -> hue class"""
    lo, hi = x.amin(0), x.amax(0); r = (hi - lo).clamp(min=1); t = (x - lo) / r; b = t > .5; bad = ((t - b.float()).abs() > .03).any(0); s = TAB[(b * torch.tensor([1, 2, 4], device=D)[:, None, None]).sum(0)]; return torch.where(hi == lo, 6, torch.where(bad, -2, s))
def template(H):
    """H: maps x 128 x 1,024 -> maps x 4 ways: on = +, off = -, every colour without its mean, the three together"""
    ok = ((H >= 0) & (H < 6)).float(); v = ON[torch.where(H < 0, 7, H)] * ok[..., None]; n = ok.sum((1, 2)); v = (v - v.sum((1, 2), keepdim=True) / n[:, None, None, None] * ok[..., None]); g = v[..., 1]; o = v.sum(-1) / (2 * (g ** 2).sum((1, 2)))[:, None, None]
    return torch.stack([torch.flip(o, [d for d, b in ((-1, 1), (-2, 2)) if f & b]) if f else o for f in range(4)], 1)
class Exact:
    def __init__(s, H): s.t = template(H); s.key = None
    def run(s, x, lst=False, K=None):
        """x: 3 x rows x columns (3 x entries), whole numbers -> for every map the best score and: channel, darkening, way round, row, column"""
        if bool((x[0] == x[1]).all() and (x[1] == x[2]).all()): x = x[:1]
        K = K or len(s.t); C = len(x); h, w = (1, x.shape[1]) if lst else x.shape[1:]; n = (1 << int(np.ceil(np.log2(w + 131072))),) if lst else (-(-h // 64) * 64, -(-w // 64) * 64); rf = (lambda y: torch.fft.fft(y, n[0])) if lst else (lambda y: torch.fft.fft2(y, n)); ir = torch.fft.ifft if lst else torch.fft.ifft2
        if s.key != n: s.f = None; s.f = rf(s.t.flatten(-2) if lst else s.t).conj(); s.key = n
        be, bi = torch.full((K,), -1., device=D), torch.zeros((K, 5), dtype=torch.long, device=D); lev = torch.tensor(DARK, device=D); todo = [(c, d) for d in range(NC) for c in range(C) if x[c].max() * DARK[d] >= 1]; step = 2 * max(1, int(1.2e7 / np.prod(n) / max(1, K / 2)))
        for i in range(0, len(todo), step):
            q = todo[i:i + step]; y = torch.floor(x[[c for c, _ in q]] * lev[[d for _, d in q]].reshape(-1, *[1] * (x.dim() - 1)))
            for _ in range(6): y = sharp_list(y) if lst else sharp(y)
            y = y / 127.5 - 1
            if len(y) % 2: y = torch.cat([y, torch.zeros_like(y[:1])])
            A = rf(torch.complex(y[::2], y[1::2])); e = ir(A[None, None] * s.f[:K, :, None])          # maps x ways x pairs x offsets
            if not lst: e = e[..., :h - 127, :w - 1023]
            m = e.shape[-1]; num = e[0, 0, 0].numel(); e = torch.view_as_real(e).movedim(-1, 0).flatten(1, 1).reshape(2, K, 4, -1, num); v, j = e.permute(1, 0, 2, 3, 4).flatten(1).max(1); lag = j % num; j = j // num; P = e.shape[3]; pair, way, part = j % P, j // P % 4, j // P // 4; k = 2 * pair + part; k = k.clamp(max=len(q) - 1)
            row, col = (torch.zeros_like(lag), torch.where(lag > w, lag - n[0], lag)) if lst else (lag // m, lag % m); g = torch.stack([torch.tensor([q[a][0] for a in k.tolist()], device=D), torch.tensor([q[a][1] for a in k.tolist()], device=D), way, row, col], 1); u = v > be; be = torch.where(u, v, be); bi = torch.where(u[:, None], g, bi)
        return be, bi
def spoil(S, g): S = S.clone(); k = torch.rand(S.shape, generator=g, device=D) < .05; S[k] = torch.randint(0, 7, (int(k.sum()),), generator=g, device=D); S[S < 0] = -1; S[H0 < 0] = -1; return S
def variants(a): return ((k, torch.round(x)) for k, x in sizes(a) if k != 2)
if __name__ == "__main__" and len(sys.argv) == 2:
    X = Exact(torch.stack([H0, torch.roll(H0, (42, 318), (0, 1))])); r = np.full((len(L), 2), -1.); I = np.zeros((len(L), 2, 6), int); t0 = time.time(); order = sorted(range(len(L)), key=lambda i: (L[i]["kind"], int(L[i]["width"]), int(L[i]["height"])))
    for c, i in enumerate(order):
        a = np.load(f"{W}/c/{L[i]['number']}.npy"); K = 2 if c % 4 == 0 else 1
        for k, (b, q) in ([(4, X.run(torch.tensor(a, device=D).T.float(), True, K))] if L[i]["kind"] == "l" else ((k, X.run(x, K=K)) for k, x in variants(a))):
            b, q = b.cpu().numpy(), q.cpu().numpy()
            for m in range(K):
                if b[m] > r[i, m]: r[i, m] = b[m]; I[i, m, 0] = k; I[i, m, 1:] = q[m]
        if c % 200 == 0: print(c, round(time.time() - t0), "s", file=sys.stderr, flush=True); np.savez(W + "/exact.npz", e=r, info=I)
    np.savez(W + "/exact.npz", e=r, info=I); print(len(order), "candidates, seconds:", round(time.time() - t0))
elif __name__ == "__main__":
    from PIL import Image; g = torch.Generator(D).manual_seed(5); rng = np.random.default_rng(56); P = [l for l in L if l["kind"] == "p"]; n = 0; KIND = ["one darkening", "each channel its own", "grey, tinted"]; hit = {k: 0 for k in KIND}; print("score e on the own picture, place right?, then the same with the resizing by another program (score, place)")
    while n < 24:
        l = P[rng.integers(len(P))]; a = np.load(f"{W}/c/{l['number']}.npy"); kind = KIND[n % 3]; k = [0, 1, 3][n // 3 % 3]
        if kind == "grey, tinted": a = np.repeat(np.rint(a @ np.array([.299, .587, .114])).astype(np.uint8)[..., None], 3, 2)
        elif np.ptp(a.astype(int), -1).mean() < 6: continue
        z = dict(variants(a))
        if k not in z: continue
        x = z[k]; y0, x0, f = int(rng.integers(x.shape[1] - 127)), int(rng.integers(x.shape[2] - 1023)), int(rng.integers(4)); p = int(rng.integers(4, 11)); d = 200. ** -rng.random(); d = (d, d, d) if kind == KIND[0] else (200. ** -rng.uniform(.5, 1), rng.uniform(.2, 1), rng.uniform(.2, 1))
        def make(x):
            s = x[:, y0:y0 + 128, x0:x0 + 1024]; s = torch.flip(s, [q for q, b in ((-1, 1), (-2, 2)) if f & b]) if f else s; y = torch.floor(s * torch.tensor(d, device=D, dtype=torch.float)[:, None, None])
            for _ in range(p): y = sharp(y)
            return spoil(classes(y), g)
        V = [make(x)]; c = np.bincount(V[0][V[0] >= 0].cpu().numpy(), minlength=7)
        if c.max() > .6 * int((H0 >= 0).sum()) or c.sum() < .5 * int((H0 >= 0).sum()): continue           # mostly one class, or mostly other hues than the six: not like BREADTH
        if k: xb = torch.tensor(np.asarray(Image.fromarray(a).resize((1024, x.shape[1]), Image.BILINEAR)), device=D).permute(2, 0, 1).float(); V.append(make(xb))
        n += 1; b, q = Exact(torch.stack(V)).run(x); ok = [t[2:] == [f, y0, x0] for t in q.tolist()]; hit[kind] += b[0].item() >= .1 and ok[0]; print(n, l["number"], l["group"], l["name"][-50:], "|", SIZE[k], "|", kind, [round(t, 4) for t in d], "| passes", p, "|", *sum(([round(t, 3), o] for t, o in zip(b.tolist(), ok)), []), flush=True)
    print("reach 0.10 at the true place, of 8 each:", hit)
