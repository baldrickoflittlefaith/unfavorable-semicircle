"""Draws the levels under black (blue-green) and over white (orange) at contrast. Black in the drawing: nothing hidden. Run from the project folder.
  python3 analysis/under-black/draw.py maps SCANFOLDER REMAKEFOLDER OUT.png NAME...     average, remainder and the same of the remake
  python3 analysis/under-black/draw.py single SCANFOLDER REMAKEFOLDER OUT.png NAME...   nine single frames, visible above, hidden levels below
  python3 analysis/under-black/draw.py scenes SCANFOLDER REMAKEFOLDER OUT.png NAME      96 stretches of one video: visible average, hidden average
  python3 analysis/under-black/draw.py composite SCANFOLDER REMAKEFOLDER OUT.png NAME ROW [first frame, rows]   ground of each frame under black"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure as M
from table import rows, load, name
from under import frames
F = ImageFont.load_default(size=13); BG = (12, 12, 12); FG = (225, 225, 225)
def tint(x, top, c): x = np.clip(np.nan_to_num(x) / top, 0, 1)[..., None]; return (x * np.array(c)).astype(np.uint8)
UN, OV = (110, 235, 225), (255, 170, 60)
def hid(Y, top): return np.maximum(tint(np.maximum(16. - Y, 0), top, UN), tint(np.maximum(Y - 235., 0), top, OV))
def pic(a, s): a = np.repeat(a[..., None], 3, 2) if a.ndim == 2 else a; return Image.fromarray(a.astype(np.uint8)).resize((s, s), Image.NEAREST)
def find(n): r = [r for r in rows if name(r).replace("♐", "").strip().startswith(n) or r[3].endswith(n)]; assert r, n; return r[0]
def signed(x, top): x = np.nan_to_num(x) / top; return tint(np.maximum(x, 0), 1, UN) + tint(np.maximum(-x, 0), 1, (200, 90, 200))
if __name__ == "__main__":
    mode, A, B, out = sys.argv[1:5]; names = sys.argv[5:]; s = 150
    if mode == "maps":
        W = Image.new("RGB", (150 + 6 * (s + 8), 40 + len(names) * (s + 8)), BG); d = ImageDraw.Draw(W)
        for j, t in enumerate(["under black: average", "not explained", "remake: average", "remake: not expl.", "over white: average", "remake: average"]): d.text((150 + j * (s + 8), 12), t, fill=FG, font=F)
        for i, n in enumerate(names):
            r = find(n); z, y = load(A, r), load(B, r); at = 40 + i * (s + 8); d.text((6, at + 8), name(r).replace("♐", "")[:18], fill=FG, font=F)
            f = lambda q, k: None if q is None or k + "m" not in q or not q[k + "e"].sum() else M.maps(q, k)
            a, b, c, e = f(z, "lo_"), f(y, "lo_"), f(z, "hi_"), f(y, "hi_"); t = max(.05, np.nanpercentile(a[0], 99.5)) if a else 1; u = max(.05, np.nanpercentile(c[0], 99.5)) if c else 1
            d.text((6, at + 30), (f"full = {t:.2f} under" if a else "none under") + "\n" + (f"full = {u:.2f} over" if c else "none over"), fill=FG, font=F)
            for j, q in enumerate([a and tint(a[0], t, UN), a and signed(a[2], t), b and tint(b[0], t, UN), b and signed(b[2], t), c and tint(c[0], u, OV), e and tint(e[0], u, OV)]):
                if q is not None: W.paste(pic(q, s), (150 + j * (s + 8), at))
    elif mode == "single":
        s = 100; W = Image.new("RGB", (150 + 9 * (s + 6), len(names) * (2 * s + 14)), BG); d = ImageDraw.Draw(W)
        for i, n in enumerate(names):
            r = find(n); z = load(A, r); T = len(z["ground"]); c = z["lo_depth"] + z["hi_depth"]; at = i * (2 * s + 14); d.text((6, at + 8), name(r).replace("♐", "")[:18] + "\nvisible\n\n\n\n\nhidden levels,\nfull = 8 levels", fill=FG, font=F)
            T = min(T, 20000); pick = [int(p[0] + np.argmax(c[p])) for p in np.array_split(np.arange(T), 9)]; t = 0  # the frame with most hidden levels in each ninth
            for Y, _, _ in frames(r[3], 512, max(pick) + 1):
                for j, p in enumerate(pick):
                    if t <= p < t + len(Y): y = Y[p - t]; W.paste(pic(np.clip((y.astype(float) - 16) * 255 / 219, 0, 255), s), (150 + j * (s + 6), at)); W.paste(pic(hid(y, 8), s), (150 + j * (s + 6), at + s + 2))
                t += len(Y)
    elif mode == "scenes":
        r = find(names[0]); Y = np.concatenate([y for y, _, _ in frames(r[3])]); s = 96; W = Image.new("RGB", (16 * (s + 4), 6 * (2 * s + 12)), BG)
        for i, p in enumerate(np.array_split(np.arange(len(Y)), 96)):
            y = Y[p].astype(float); x, q = (i % 16) * (s + 4), (i // 16) * (2 * s + 12); W.paste(pic(np.clip((y - 16) * 255 / 219, 0, 255).mean(0), s), (x, q)); a = np.maximum(16 - y, 0).mean(0); b = np.maximum(y - 235, 0).mean(0)
            W.paste(pic(np.maximum(tint(a, max(1, a.max()), UN), tint(b, max(1, b.max()), OV)), s), (x, q + s + 2))
    else:
        P, L = names[0], float(names[1]); R = [r for r in rows if r[0].endswith(", " + P)] if any(r[0].endswith(", " + P) for r in rows) else [find(P)]
        num = lambda r: int(name(r).replace("♐", "").strip().split("-")[0].split(" ")[1]) if len(R) > 1 else 0
        seen = {}; [seen.setdefault(num(r), r) for r in sorted(R, key=lambda r: num(r)) if len(R) == 1 or name(r).replace("♐", "").strip().split("-")[0].split(" ")[1].isdigit()]
        g = np.concatenate([load(A, seen[k])["ground"] for k in sorted(seen)]); n = int(len(g) / L); w = int(np.floor(L)); ix = np.minimum((np.arange(n)[:, None] * L).round().astype(int) + np.arange(w), len(g) - 1); y = g[:, 1][ix]; res = M.left(g, "lo_")[2][ix]
        vis = np.clip((y - 16) * 255 / 219, 0, 255); ims = [np.repeat(vis[..., None], 3, 2).astype(np.uint8), np.maximum(tint(np.maximum(16 - y, 0), .3, UN), tint(np.maximum(y - 235, 0), .6, OV)), signed(res, .15)]
        k = min(4, max(1, 500 // w)); W = Image.new("RGB", (3 * (w * k + 10), n * k + 30), BG); d = ImageDraw.Draw(W)
        for j, (im, t) in enumerate(zip(ims, ["visible: brightness of each frame", "ground under black (full = 0.3 level), over white (0.6)", "under black, less what the visible color gives (full = 0.15)"])): W.paste(Image.fromarray(im).resize((w * k, n * k), Image.NEAREST), (j * (w * k + 10), 30)); d.text((j * (w * k + 10) + 4, 8), t, fill=FG, font=F)
    W.save(out)
