"""The pictures.   PY -B analysis/undither/figures.py WORK   (needs the .npz files that choose.py and made.py write there)"""
import sys, os; sys.path.insert(0, "analysis/undither")
import numpy as np, panels, matplotlib
from made import dens
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
W = sys.argv[1]; O = "analysis/undither/"; BG = (12, 12, 12); INK = (232, 232, 232); F = ImageFont.truetype(os.path.join(matplotlib.get_data_path(), "fonts/ttf/DejaVuSans.ttf"), 44)
f = lambda n: n.replace(",", "").replace(" ", "-"); u8 = lambda a: np.clip(a, 0, 255).round().astype(np.uint8)
big = lambda a, z, how: Image.fromarray(u8(a)).resize((a.shape[1] * z, a.shape[0] * z), how)
def bright(t, p=.6): m = t.max(2, keepdims=True); return t / np.maximum(m, 1e-6) * 255 * np.clip(m / np.quantile(m, .998), 0, 1) ** p       # brightness raised, hue kept
def even(t):
    "each place divided by the mean brightness around it (40 pixels, never under 6 levels); hue kept"
    m = t.max(2); e = m / (gaussian_filter(m, 40, mode="nearest") + 6); e = np.clip(e / np.quantile(e, .998), 0, 1) ** .7; return t / np.maximum(m, 1e-6)[..., None] * 255 * e[..., None]
def sheet(items, name, below=False):
    "items: (words, picture), side by side or one below the other"
    if below:
        s = Image.new("RGB", (items[0][1].width + 48, sum(i.height + 84 for _, i in items) + 16), BG); d = ImageDraw.Draw(s); y = 8
        for t, i in items: d.text((24, y), t, font=F, fill=INK); s.paste(i, (24, y + 60)); y += i.height + 84
        s.save(O + name, optimize=True); print(name, s.size); return
    w = sum(i.width for _, i in items) + 24 * (len(items) + 1); h = max(i.height for _, i in items) + 100; s = Image.new("RGB", (w, h), BG); d = ImageDraw.Draw(s); x = 24
    for t, i in items: d.text((x, 16), t, font=F, fill=INK); s.paste(i, (x, 76)); x += i.width + 24
    s.save(O + name, optimize=True); print(name, s.size)
if __name__ == "__main__":
    P = panels.everything(); T = {}
    for n, p in P.items():
        if not os.path.exists(f"{W}/{f(n)}.npz"): print("missing:", n); continue
        wide = p["y"].shape[1] > 384; Z = 2 if wide else 4 if p["y"].shape[1] < 340 else 3; z = np.load(f"{W}/{f(n)}.npz"); t = dens(z["q"], z["C"]); T[n] = t; dots = p["raw"].copy(); full = p["y"] >= 0
        if n.startswith("strip"): dots[~full] = 0
        if "bright" in n or n.startswith("strip"): dots[dots.max(2) < 200] = 0
        sheet([(("Rows moved back" if n[0] == "J" else "As sent"), big(dots, Z, 0)), ("Estimate, true shades", big(t, Z, 3))], f"{f(n)}-beside.png", wide); big(even(t), Z, 3).save(O + f"{f(n)}-evened.png", optimize=True); big(255 - bright(t), Z, 3).save(O + f"{f(n)}-negative.png", optimize=True)
        k = f"{W}/trust-{f(n)}.npz"
        if os.path.exists(k):
            v = np.load(k); e = v["tr"].max(2); s = v["t"].max(2); r = s / np.maximum(e, .5)             # shade over its error
            c = np.zeros(e.shape + (3,)); c[:] = (60, 60, 60); c[r >= 2] = (86, 180, 233); c[r >= 4] = (240, 228, 66); sheet([("Estimate, brightened", big(bright(t), Z, 3)), ("Blue 2, yellow 4 times its error", big(c, Z, 0))], f"{f(n)}-trust.png", wide)
    for how, fn in (("true shades", lambda t: t), ("brightened", bright)):
        g = np.zeros((769, 769, 3)); g[:] = 12
        for n in ("top left", "top right", "bottom left", "bottom right, bright dots", "bottom right"): y, x = P[n]["off"]; t = fn(T[n]); g[y:y + t.shape[0], x:x + t.shape[1]] = t
        a, b = (fn(T[k]) for k in ("strip, even rows", "strip, odd rows")); g[676:769, :384] = np.where((np.arange(676, 769) % 2 == 0)[:, None, None], a, b)      # rows of each kind from their own estimate
        i = big(g, 2, 3); s = Image.new("RGB", (1586, 1640), BG); d = ImageDraw.Draw(s); d.text((24, 14), "GOLDEN, estimated, " + how, font=F, fill=INK); s.paste(i, (24, 80)); s.save(O + ("golden-together.png" if how[0] == "t" else "golden-together-brightened.png"), optimize=True)
    m = np.load(f"{W}/made.npz"); n = "photograph 1"; t, d, b, a = m[n]
    sheet([("Truth", big(t * 1.5, 2, 3)), ("Dots", big(d, 2, 0)), ("Plain average", big(b * 1.5, 2, 3)), ("Our estimate", big(a * 1.5, 2, 3))], "control-photograph.png")
