"""The band of bars in BROTHER, read against words.   nice PY -B analysis/drawn-letters/brother_band.py WORK > analysis/drawn-letters/brother_band.txt"""
import sys; sys.path.insert(0, "analysis/drawn-letters")
import tilt as TL
from read import *
from scipy.ndimage import gaussian_filter as gf
a = pictures(W)["BROTHER"][0] / 255; a = np.concatenate([a, np.roll(a, 0, 0)], 1)[340:480, 470:630]; tt = lambda x, d: TL.tilt(torch.from_numpy(x.copy()).permute(2, 0, 1).to(dev), d)
FN = [p for p in fonts() if p.endswith(("LiberationSans-Regular.ttf", "LiberationSerif-Regular.ttf", "LiberationSans-Bold.ttf", "DejaVuSansCondensed.ttf", "DejaVuSansMono.ttf"))]; FO = [ImageFont.truetype(p, 48) for p in FN]
R5 = [w for w in REAL if len(w) <= 5][:700]; S5 = [SHUF[REAL.index(w)] for w in R5]; WL = R5 + S5; TPL = {}
def tpl():
    for L in (3, 4, 5):
        ix = [i for i, w in enumerate(WL) if len(w) == L]
        for cap in (22, 24, 26, 28, 30, 32):
            for f in range(5):
                for st in (.7, .9):
                    for low in (0, 1):
                        t = [draw(WL[i].lower() if low else WL[i], FO[f], cap, st, 0, "outline") for i in ix]; h, w = max(x.shape[0] for x in t), max(x.shape[1] for x in t)
                        if w > 120: w = 120
                        c = np.zeros((len(t), h, w), np.float32)
                        for k, x in enumerate(t): x = x[:, :w]; o = (w - x.shape[1]) // 2; c[k, h - x.shape[0]:, o:o + x.shape[1]] = x
                        c = torch.from_numpy(c).to(dev); c = blur(c); c -= c.mean((1, 2), keepdim=True); c /= c.flatten(1).norm(dim=1)[:, None, None] + 1e-6; yield np.array(ix), low, c.half().cpu()
ker = torch.tensor([.25, .5, .25], device=dev)
def blur(c): c = F.conv2d(c[:, None], ker.view(1, 1, 3, 1), padding=(1, 0)); return F.conv2d(c, ker.view(1, 1, 1, 3), padding=(0, 1))[:, 0]
ALL = list(tpl()); print("words", len(R5), "and as many shuffled; sets of drawings", len(ALL), flush=True)
def best(x, turns=(0, 2, 4, 6)):
    B = torch.zeros(2 * len(WL), device=dev)
    for r in turns:
        y = turn(torch.nan_to_num(x), r); m = torch.isfinite(turn(x, r)).float(); p = Plane(blur(y[None])[0], m)
        for ix, low, c in ALL:
            z = p.like(c.to(dev).float())
            if z is not None: j = torch.from_numpy(ix + low * len(WL)).to(dev); B[j] = torch.maximum(B[j], z[0])
    B = B.cpu().numpy(); LN = np.array([len(w) for w in WL]); Z = np.full(len(B), -9.)
    for low in (0, 1):
        for L in (3, 4, 5): i = np.flatnonzero(LN == L) + low * len(WL); s = i[i - low * len(WL) >= len(R5)]; Z[i] = (B[i] - B[s].mean()) / B[s].std()
    o = np.argsort(-Z); q = o % len(WL) < len(R5); return WL[o[0] % len(WL)], Z[o[q][0]], Z[o[~q][0]], [WL[j % len(WL)] for j in o[:6]]
def halves(x):
    "x before turning: the pixels of odd and of even diagonals, the others taken as not shown and filled by their neighbours"
    yy, xx = np.mgrid[:x.shape[0], :x.shape[1]]; out = []
    for k in (0, 1): m = ((yy + xx) % 2 == k)[..., None]; n = np.nan_to_num(x) * m; nb = (np.roll(n, 1, 0) + np.roll(n, -1, 0) + np.roll(n, 1, 1) + np.roll(n, -1, 1)) / 4; out.append(np.where(m, x, nb).astype(np.float32))
    return out
def test(x, deg, name):
    v = [best(tt(y, deg).mean(0)) for y in [x] + halves(x)]; good = v[0][1] - v[0][2] >= .5 and v[0][0] == v[1][0] == v[2][0]; print(f"{name}: whole {v[0][0]} real {v[0][1]:.2f} shuffled {v[0][2]:.2f}, first {v[0][3]} | halves {v[1][0]}, {v[2][0]} -> {'PASS' if good else 'no'}", flush=True); return v, good
g = np.random.default_rng(8); full = pictures(W)["BROTHER"][0] / 255; e = np.unravel_index(np.argmin(F.avg_pool2d(torch.from_numpy(full.mean(2))[None, None], (100, 140), 20)[0, 0].numpy()), (21, 19)); Y, X = e[0] * 20, e[1] * 20; print("empty part at row, column", Y, X); n = 0
for i in range(6):
    s = str(g.choice([w for w in R5 if len(w) >= 3])); s = s if i % 2 else s.lower(); t = draw(s, FO[g.integers(5)], float(g.uniform(23, 31)), float(g.uniform(.7, .95)), 0, "outline"); D = 100; im = np.zeros((D, 140), np.float32); t = t[:60, :100]; im[20:20 + t.shape[0], 20:20 + t.shape[1]] = t; im = np.asarray(Image.fromarray(im).rotate(-45, Image.BILINEAR)); o = full[Y:Y + D, X:X + 140].copy(); o = np.clip(o + im[..., None] * .7, 0, 1).astype(np.float32); v, k = test(o, 45, f"planted by this program: {s.upper()}"); n += k and v[0][0] == s.upper()
print("planted words read:", n, "of 6")
test(a.astype(np.float32), 45, "THE BAND"); test(a.astype(np.float32)[:, ::-1], 45, "the picture mirrored, control (the band is then across the reading direction)")
