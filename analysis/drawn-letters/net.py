"""The detector for drawn text: training.   nice PY -B analysis/drawn-letters/net.py WORK SEED FOLD...     (writes WORK/net-SEED-FOLD.pt)
A picture is scored only by the network of its own fold, which never saw the picture or a relative of it. Every text in training is drawn by this program: planted, not found."""
import glob, sys, time, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from PIL import Image, ImageDraw, ImageFont
torch.set_num_threads(1)
dev = "cuda" if torch.cuda.is_available() else "cpu"
FOLDS = [{"harvest", "loyal", "lock", "fond", "run", "gen", "el", "season4", "delock", "strand"}, {"golden", "rapid", "bring", "cfo", "fmi", "lee", "season5", "season6", "lanyard", "node"},
         {"broad", "clean", "sn", "port", "coef", "ria", "season7b", "mul", "second"}, {"brill", "brother", "jalvinsach", "form", "revi", "cab", "dual", "season16", "season17"}]
FOLDS = [FOLDS[0] | FOLDS[1], FOLDS[2] | FOLDS[3]]             # change 1 of CHECKS.txt: two folds
fold = lambda fam: [i for i, s in enumerate(FOLDS) if fam in s][0]
def pictures(W):
    Z = np.load(W + "/pictures.npz"); return {k.split("|")[0]: (Z[k], k.split("|")[1]) for k in Z.files}
WORDS = open("analysis/pictures-study/textfit.py").read().split('words = open')[1].split('else "')[1].split('".split()')[0].split()
def fonts():
    b = [f for f in glob.glob("/usr/share/fonts/**/*.ttf", recursive=True) if any(k in f for k in ("Liberation", "DejaVuS", "NotoSans-", "NotoSerif-", "Inconsolata-Regular", "Inconsolata-Bold", "NotoSansMono-"))]; return sorted(b)
def draw(text, font, cap, stretch=1., lean=0., style="fill", g=None):
    "text drawn at a capital's height of `cap` pixels, by reduction from a large drawing; 0 to 1"
    f = ImageFont.truetype(font, 48) if isinstance(font, str) else font; x0, y0, x1, y1 = f.getbbox(text); c0, c1 = f.getbbox("H")[1], f.getbbox("H")[3]; k = cap / (c1 - c0)
    im = Image.new("L", (x1 - x0 + 16, y1 - y0 + 16), 0); ImageDraw.Draw(im).text((8 - x0, 8 - y0), text, 255, f)
    if lean: im = im.rotate(lean, Image.BICUBIC, expand=True)
    im = im.resize((max(3, round(im.width * k * stretch)), max(3, round(im.height * k))), Image.BOX); a = np.asarray(im, np.float32) / 255; a = a / max(a.max(), .2)
    if style == "outline":
        p = np.pad(a > .4, 2); n = p.copy()
        for d in ((0, 1), (0, -1), (1, 0), (-1, 0)): n |= np.roll(p, d, (0, 1))
        a = (n & ~p).astype(np.float32)
    elif style == "hard": a = (a > .45).astype(np.float32)
    return a
def phrase(g):
    n = g.integers(1, 7) if g.random() < .6 else g.integers(7, 16); w = [str(g.choice(WORDS)) if g.random() < .75 else "".join(g.choice(list("abcdefghijklmnopqrstuvwxyz0123456789"), g.integers(2, 9))) for _ in range(n)]; t = " ".join(w); r = g.random()
    return t.upper() if r < .4 else t.title() if r < .5 else t[:1].upper() + t[1:] if r < .7 else t
class Net(nn.Module):
    def __init__(s, c=32):
        super().__init__(); L = lambda a, b, d=1, k=3, st=1: nn.Sequential(nn.Conv2d(a, b, k, st, d * (k // 2), d, bias=False), nn.BatchNorm2d(b), nn.ReLU(True))
        s.f = nn.Sequential(L(7, c), L(c, c), L(c, 2 * c, st=2), L(2 * c, 2 * c), L(2 * c, 3 * c, st=2), L(3 * c, 3 * c), L(3 * c, 3 * c, 2), L(3 * c, 3 * c, 4), L(3 * c, 3 * c, 2), nn.Conv2d(3 * c, 1, 1))
    def forward(s, x): return s.f(x)[:, 0]
def inputs(x):
    "x: batch x 3 x h x w, 0 to 1, NaN = not shown -> 7 channels: colours, colours against their surroundings, shown"
    m = torch.isfinite(x[:, :1]).float(); x = torch.nan_to_num(x); b = lambda y: F.avg_pool2d(F.pad(y, (8, 8, 8, 8), mode="reflect"), 17, 1); n = b(m) + 1e-3; mu = b(x * m) / n; sd = (b(x * x * m) / n - mu * mu).clamp(min=0).sqrt()
    return torch.cat([x, (x - mu) * m / (sd + .02) / 3, m], 1)
def backdrop(g, pool, H, W):
    if g.random() < .2:
        k = g.integers(5); a = np.zeros((H, W), np.float32)
        if k == 0: a = (g.random((H, W)) < g.uniform(.02, .6)).astype(np.float32)
        elif k == 1: a = np.repeat(g.random((H, 1)), W, 1).astype(np.float32); a = a if g.random() < .5 else np.where(g.random((H, W)) < a, 1, 0).astype(np.float32)
        elif k == 2:
            im = Image.new("L", (W, H)); d = ImageDraw.Draw(im)
            for _ in range(g.integers(5, 80)): q = g.integers(0, [W, H]); r = q + g.integers(-40, 41, 2); d.line([*map(int, q), *map(int, r)], 255)
            a = np.asarray(im, np.float32) / 255
        elif k == 3:
            from scipy.ndimage import gaussian_filter as gf; a = gf(g.standard_normal((H, W)), g.uniform(.5, 6)); a = (a - a.min()) / np.ptp(a)
            if g.random() < .5: a = (a > np.quantile(a, g.uniform(.3, .9))).astype(float)
            if g.random() < .5: a = np.abs(np.diff(a, axis=0, prepend=0)) + np.abs(np.diff(a, axis=1, prepend=0))
        a = np.asarray(a, np.float32); a = np.repeat(a[..., None], 3, 2) * g.uniform(.3, 1, 3).astype(np.float32); return a if g.random() < .5 else a[..., ::-1].copy()
    a = pool[g.integers(len(pool))]; r = g.integers(8); a = np.rot90(a, r % 4); a = a[:, ::-1] if r > 3 else a
    if g.random() < .25 and min(a.shape[:2]) >= 100:
        y, x = g.integers(0, max(1, a.shape[0] - 2 * H + 1)), g.integers(0, max(1, a.shape[1] - 2 * W + 1)); a = a[y:y + 2 * H, x:x + 2 * W]; h, w = a.shape[0] // 2 * 2, a.shape[1] // 2 * 2; b = a[:h, :w].reshape(h // 2, 2, w // 2, 2, 3); a = np.nan_to_num(b).sum((1, 3)) / np.maximum(np.isfinite(b).sum((1, 3)), 1)
    y, x = g.integers(0, max(1, a.shape[0] - H + 1)), g.integers(0, max(1, a.shape[1] - W + 1)); c = a[y:y + H, x:x + W]; o = np.full((H, W, 3), np.nan, np.float32); o[:c.shape[0], :c.shape[1]] = c
    if g.random() < .3: o = 1 - o
    return o[..., g.permutation(3)].copy()
def blend(o, a, y, x, g, style=None, amount=None, chans=None, woven=None, sign=None):
    "text a (0 to 1) laid into picture o at y, x; changes o"
    h, w = a.shape; H, W = o.shape[:2]; y0, x0 = max(y, 0), max(x, 0); y1, x1 = min(y + h, H), min(x + w, W)
    if y1 <= y0 or x1 <= x0: return
    a = a[y0 - y:y1 - y, x0 - x:x1 - x]; q = o[y0:y1, x0:x1]; style = g.choice(["add", "replace", "dots", "black"], p=[.4, .35, .15, .1]) if style is None else style; amount = g.uniform(.2, 1) if amount is None else amount
    c = (g.random(3) < .7) if chans is None else np.asarray(chans, bool); c = c if c.any() else np.eye(3, dtype=bool)[g.integers(3)]; woven = g.random() < .1 if woven is None else woven
    t = a.copy()
    if woven: k = np.zeros_like(t); k[(-y0) % 2::2, (-x0) % 2::2] = 1; t = t * k
    if style == "dots": t = t * (g.random(t.shape) < g.uniform(.4, .95))
    t = t[..., None] * c
    if sign is None and g.random() < .3:   # change 5: the colour changes along the line
        k = np.repeat(g.uniform(.1, 1, (1, 40, 3)), max(4, w // 8), 1)[:, :t.shape[1]]
        if k.shape[1] == t.shape[1]: t = t * k
    col = g.uniform(.6, 1, 3) if g.random() < .5 else np.ones(3)
    if style == "add": q += (t * amount * (g.choice([-1, 1]) if sign is None else sign) * col).astype(np.float32); np.clip(q, 0, 1, q)
    elif style == "black": q *= (1 - t).astype(np.float32)
    else: k = t * amount; q[:] = q * (1 - k) + (k * (col if sign in (None, 1) and g.random() < .75 or sign == 1 else 0)).astype(np.float32)
def batch(g, pool, F_, n=32, H=96, W=192):
    X = np.empty((n, H, W, 3), np.float32); Y = np.zeros((n, H, W), np.float32)
    for i in range(n):
        X[i] = backdrop(g, pool, H, W)
        for _ in range(g.choice([0, 1, 2], p=[.35, .4, .25])):
            cap = float(np.exp(g.uniform(np.log(3), np.log(8)) if g.random() < .5 else g.uniform(np.log(6), np.log(26)))); a = draw(phrase(g), F_[g.integers(len(F_))], cap, g.uniform(.55, 1.) if g.random() < .6 else g.uniform(.8, 1.4), g.uniform(-8, 8) if g.random() < .4 else 0, g.choice(["fill", "hard", "outline"], p=[.35, .3, .35])); h, w = a.shape
            y = int(g.integers(-2, max(1, H - h // 2))); x = int(g.integers(-w // 2, W - 20)) if w < 1.5 * W else int(g.integers(-(w - W), 1)); blend(X[i], a, y, x, g)
            r = np.maximum.reduceat(a, np.arange(0, w, 1), 1).max(0) > .3; c = min(int(cap) + 1, w); from_ = np.convolve(r, np.ones(c), "same")[:w] > 0; col = (a > .3).any(1); yy = np.flatnonzero(col)
            if len(yy): box = np.zeros((h, w), np.float32); box[yy[0]:yy[-1] + 1, from_] = 1; y0, x0 = max(y, 0), max(x, 0); y1, x1 = min(y + h, H), min(x + w, W); Y[i, y0:y1, x0:x1] = np.maximum(Y[i, y0:y1, x0:x1], box[y0 - y:y1 - y, x0 - x:x1 - x])
    return X, Y
def pool(W, f):
    out = []
    for n, (a, fam) in pictures(W).items():
        if fold(fam) == f or fam.startswith("season") or fam in ("lanyard", "delock") and ("tenth" in n or "frame " in n) and n[-6:] not in ("tenth 0", "rhythm", "ame 60"): continue
        if "tenth" in n and "0" not in n: continue
        a = a / 255
        if n == "HARVEST": a = a.copy(); a[287:301, 372:] = 0
        if n == "HARVEST top right": a = a.copy(); a[285:299] = 0
        if n in ("GOLDEN, 2022 copy", "GOLDEN, video"): a = a.copy(); a[358:374, 380:] = 0
        if n.startswith("GOLDEN top right, first"): a = a.copy(); a[358:374] = 0
        if n.startswith("GOLDEN top right, second"): a = a.copy(); a[178:188] = 0
        k = max(1, round(np.sqrt(a.shape[0] * a.shape[1]) / 150)); out += [a] * min(k, 6)
    return out
if __name__ == "__main__":
    W, seed = sys.argv[1], int(sys.argv[2])
    for f in map(int, sys.argv[3:]):
        g = np.random.default_rng(100 * seed + f); torch.manual_seed(100 * seed + f); B = pool(W, f); F_ = [ImageFont.truetype(p, 48) for p in fonts()]; net = Net(); net.load_state_dict(torch.load(f'{W}/net-{seed}-{f}.pt', map_location='cpu')); net = net.to(dev); N = 4000
        opt = torch.optim.AdamW(net.parameters(), 2e-3, weight_decay=1e-3); sch = torch.optim.lr_scheduler.OneCycleLR(opt, 3e-3, N, pct_start=.1); t = time.time(); run = 0
        for s in range(N):
            X, Y = batch(g, B, F_); X = torch.from_numpy(X).to(dev).permute(0, 3, 1, 2); Y = F.avg_pool2d(torch.from_numpy(Y).to(dev)[:, None], 4)[:, 0]
            with torch.autocast(dev, dtype=torch.bfloat16): z = net(inputs(X))
            l = F.binary_cross_entropy_with_logits(z.float(), (Y > .5).float()); opt.zero_grad(); l.backward(); opt.step(); sch.step(); run = .99 * run + .01 * l.item() if s else l.item()
            if s % 500 == 499: print(f"seed {seed} fold {f} step {s + 1} loss {run:.4f} seconds {time.time() - t:.0f}", flush=True)
        torch.save(net.state_dict(), f"{W}/net-{seed}-{f}.pt")
