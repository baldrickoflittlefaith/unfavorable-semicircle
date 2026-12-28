"""Shared by search.py and control.py: filters, spectrum flattening, targets. Needs torch."""
import numpy as np, torch, torch.nn.functional as F, math
DEV = "cuda" if torch.cuda.is_available() else "cpu"
if DEV == "cuda": torch.cuda.set_per_process_memory_fraction(min(1, 1.6e9 / torch.cuda.get_device_properties(0).total_memory))
NAMES = ["plain", "Sobel", "Laplacian size", "Laplacian +", "Laplacian -", "blur1-blur2 size", "local range"]
def conv(x, k): r = k.shape[-1] // 2; return F.conv2d(F.pad(x, (r, r, r, r), mode="circular"), k[None, None].to(x))
def gauss(s): r = int(3 * s + 1); t = torch.arange(-r, r + 1.); g = torch.exp(-t ** 2 / 2 / s / s); g /= g.sum(); return g[:, None] * g[None]
SX = torch.tensor([[-1., 0, 1], [-2, 0, 2], [-1, 0, 1]]); LAP = torch.tensor([[0., 1, 0], [1, -4, 1], [0, 1, 0]]); G1, G2 = gauss(1), gauss(2)
def cut(x):
    s = x.flatten(1); st = max(1, s.shape[1] // 65536); q = torch.quantile(s[:, ::st], torch.tensor([.83, .97], device=x.device), dim=1)
    lo, hi = q[0].view(-1, 1, 1, 1), q[1].view(-1, 1, 1, 1); return (torch.minimum(x, hi) - lo).clamp(min=0)
def filt(x, which):
    """x: (n,1,h,w), tiles. Returns (n * len(which), h, w)"""
    o = []
    for w in which:
        if w == 0: o.append(x)
        elif w == 1: o.append(cut(torch.hypot(conv(x, SX), conv(x, SX.T))))
        elif w in (2, 3, 4): l = conv(x, LAP); o.append(cut(l.abs() if w == 2 else l if w == 3 else -l))
        elif w == 5: o.append(cut((conv(x, G1) - conv(x, G2)).abs()))
        elif w == 6: p = F.pad(x, (1, 1, 1, 1), mode="circular"); o.append(cut(F.max_pool2d(p, 3, 1) + F.max_pool2d(-p, 3, 1)))
    return torch.stack(o, 1).flatten(0, 1).squeeze(1)
def rings(h, w, sy=1., sx=1.):
    y = torch.fft.fftfreq(h, 1 / h, device=DEV) * sy; x = torch.fft.rfftfreq(w, 1 / w, device=DEV) * sx; return torch.hypot(y[:, None], x[None])
_R = {}
if DEV == "cuda": torch.backends.cuda.cufft_plan_cache.max_size = 12
def flatten(x, band, scale=1., grid=None):
    """Spectrum of x (n,h,w) with every ring of waves at equal strength, band kept (in waves per 512 points), on a smaller grid; unit energy as a picture."""
    h, w = x.shape[-2:]; key = (h, w, band, scale, grid)
    if key not in _R:
        r = rings(h, w) / scale; m = (r >= band[0]) & (r <= band[1]); b = (rings(h, w)).round().long(); g = grid or h
        if len(_R) > 40: _R.clear()
        _R[key] = (m, b, g, torch.cat([torch.arange(g // 2), torch.arange(h - g // 2, h)]).to(DEV) if g < h else None)
    m, b, g, iy = _R[key]; f = torch.fft.rfft2(x - x.mean((-2, -1), keepdim=True)); n = int(b.max()) + 1
    p = torch.zeros(len(x), n, device=x.device).index_add_(1, b.flatten(), (f.abs() ** 2).flatten(1)); c = torch.zeros(n, device=x.device).index_add_(0, b.flatten(), torch.ones(b.numel(), device=x.device))
    f = f / (p / c).clamp(min=1e-12).sqrt()[:, b.flatten()].view(f.shape) * m
    if iy is not None: f = f[:, iy][:, :, :g // 2 + 1]
    wt = torch.full((f.shape[-1],), 2., device=x.device); wt[0] = 1
    e = ((f.abs() ** 2) * wt).sum((-2, -1), keepdim=True).clamp(min=1e-12); return f / e.sqrt()
COARSE, FINE = (6., 100.), (6., 220.); NEFF = {COARSE: math.pi * (100 ** 2 - 36), FINE: math.pi * (220 ** 2 - 36)}
def turns(a): return [np.rot90(b, r).copy() for b in (a, a[:, ::-1]) for r in range(4)]
def target(I):
    """BROTHER's brightness, clipped at its 97th percentile."""
    g = I.mean(2) if I.ndim == 3 else I; return np.minimum(g, np.quantile(g, .97)).astype(np.float32)
def decoy(g, seed):
    r = np.random.default_rng(seed); a = g if seed <= 4 else g.T; b = a.reshape(16, 32, 512)[r.permutation(16)]; b = np.concatenate([np.roll(x, r.integers(512), 1) for x in b]); return b if seed <= 4 else b.T
def channels(a):
    """list of (name, picture): R G B alpha grey, flat ones left out"""
    a = a.astype(np.float32); c = {1: ["grey"], 2: ["grey", "alpha"], 3: ["R", "G", "B"], 4: ["R", "G", "B", "alpha"]}[a.shape[2]]; o = [(n, a[..., i]) for i, n in enumerate(c)]
    if a.shape[2] >= 3:
        if (a[..., 0] == a[..., 1]).all() and (a[..., 0] == a[..., 2]).all(): o = [("grey", a[..., 0])] + o[3:]
        else: o.append(("grey", a[..., :3].mean(2)))
    return [(n, x) for n, x in o if x.std() > .5]
def resize(x, h, w=None): return F.interpolate(x, (h, w or h), mode="bilinear", antialias=True, align_corners=False)
def stageA(ch, TC, TF, k_=(1, 2, 3, 4)):
    """best over everything, per target. TC, TF: conj spectra (T*8, ..) coarse and fine. Returns T rows (z, likeness, sign, res, k, channel, filter, turn, dy, dx)"""
    X = torch.tensor(np.stack([x for _, x in ch]), device=DEV)[:, None]; T = len(TC) // 8; best = [(-1.,)] * T
    for k in k_:
        m = math.ceil(512 / k); f = filt(resize(X, m), range(7)); f = f.repeat(1, k, k)[:, :512, :512]
        for res, band, tg, g in (("coarse", COARSE, TC, 256), ("fine", FINE, TF, 512)):
            s = flatten(f, band, 1., g if g < 512 else None)
            for i in range(len(s)):
                c = torch.fft.irfft2(s[i] * tg, s=(g, g)).flatten(1) * g * g; hi, ih = c.max(1); lo, il = c.min(1); neg = -lo > hi; v = torch.where(neg, -lo, hi).view(T, 8); ix = torch.where(neg, il, ih).view(T, 8); neg = neg.view(T, 8); vv, o = v.max(1)
                for t, (a, q, j, n) in enumerate(zip(vv.tolist(), o.tolist(), ix.gather(1, o[:, None])[:, 0].tolist(), neg.gather(1, o[:, None])[:, 0].tolist())):
                    z = a * NEFF[band] ** .5 / k   # a texture repeated k x k has k*k times fewer free values
                    if z > best[t][0]: best[t] = (z, a, -1 if n else 1, res, k, ch[i // 7][0], i % 7, q, j // g * 512 // g, j % g * 512 // g)
    return best
SIZES = [round(512 * 1.015 ** i / 2) * 2 for i in range(-93, 94)]
def stageB(ch, TC, TP, step=1):
    """TP: flattened targets as pictures on the 256 grid, (T*8,256,256), unit energy"""
    X = torch.tensor(np.stack([x for _, x in ch]), device=DEV)[:, None]; T = len(TC) // 8; best = [(-1.,)] * T; big = [i for i, (n, _) in enumerate(ch) if n in ("grey", "alpha")]; g = 256
    for m in SIZES[::step]:
        if m > 1024 and min(ch[0][1].shape) < 1000: break   # a small file blown up more than twice has no 2-pixel lines
        if m <= 512: fl = (0, 1, 2); use = big; f = filt(resize(X[big], m), fl); r = -(-512 // m); s = flatten(f.repeat(1, r, r)[:, :512, :512], COARSE, 1., 256); G = 256
        else: fl = (0, 1); use = big; m = round(m / 8) * 8; f = filt(resize(X[big], m), fl); G = m // 2; s = flatten(f, COARSE, m / 512, G); _R.clear() if m > 1024 else None; del f; torch.cuda.empty_cache() if m > 1024 else None; TT = torch.conj(torch.fft.rfft2(TP, s=(G, G))); pic = torch.fft.irfft2(s, s=(G, G)); box = torch.zeros(G, G, device=DEV); box[:256, :256] = 1; bf = torch.conj(torch.fft.rfft2(box)); en = torch.fft.irfft2(torch.fft.rfft2(pic ** 2) * bf, s=(G, G)); en = en.clamp(min=.1 * en.mean((-2, -1), keepdim=True)).sqrt()
        for i in range(len(s)):
            q8 = []
            for u in range(0, 8 * T, 8 if m > 1024 else 40):
                v = slice(u, u + (8 if m > 1024 else 40)); c = (torch.fft.irfft2(s[i] * TC[v], s=(G, G)) * G * G if m <= 512 else torch.fft.irfft2(s[i] * TT[v], s=(G, G)) / en[i]).flatten(1); q8.append((*c.max(1), *c.min(1)))
            hi, ih, lo, il = (torch.cat(z) for z in zip(*q8)); neg = -lo > hi; v = torch.where(neg, -lo, hi).view(T, 8); ix = torch.where(neg, il, ih).view(T, 8); neg = neg.view(T, 8); vv, o = v.max(1)
            for t, (a, q, j, n) in enumerate(zip(vv.tolist(), o.tolist(), ix.gather(1, o[:, None])[:, 0].tolist(), neg.gather(1, o[:, None])[:, 0].tolist())):
                z = a * NEFF[COARSE] ** .5 * min(1, m / 512)
                if z > best[t][0]: best[t] = (z, a, -1 if n else 1, "coarse", m, ch[use[i // len(fl)]][0], fl[i % len(fl)], q, j // G * 2, j % G * 2)
    return best
def targets(pics):
    """list of 512 x 512 pictures -> coarse, fine conj spectra and coarse pictures, 8 orientations each"""
    a = torch.tensor(np.stack([u for p in pics for u in turns(p)]), device=DEV); c = flatten(a, COARSE, 1., 256); p = torch.fft.irfft2(c, s=(256, 256)); return torch.conj(c), torch.conj(flatten(a, FINE)), p / (p ** 2).sum((-2, -1), keepdim=True).sqrt()
