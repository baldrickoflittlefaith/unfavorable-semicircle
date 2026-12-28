"""candidates.png and tilt.png: every place the detectors put above the copies without text, in its own pixels, not smoothed.   PY -B analysis/drawn-letters/sheets.py WORK"""
import csv, re, sys, numpy as np
sys.path.insert(0, "analysis/drawn-letters"); from tilt import *
Font = ImageFont.load_default(13)
def sheet(items, name):
    im = Image.new("RGB", (1900, 4000), (0, 0, 40)); d = ImageDraw.Draw(im); x = y = H = 0
    for t, q in items:
        k = max(1, min(6, 600 // q.shape[1])); q = Image.fromarray(q).resize((q.shape[1] * k, q.shape[0] * k), 0); wd = max(q.width, 330)
        if x + wd > 1900: x, y, H = 0, y + H + 24, 0
        d.text((x, y), t, (255, 255, 0), Font); im.paste(q, (x, y + 17)); x += wd + 8; H = max(H, q.height)
    im.crop((0, 0, 1900, y + H + 20)).save(HERE + name); print(name, y + H + 20, len(items))
P = pictures(W); u8 = lambda a: np.clip(np.nan_to_num(a), 0, 255).astype(np.uint8); A = []
for i, c in enumerate(csv.DictReader(open(HERE + "candidates.tsv"), delimiter="\t")):
    y0, x0, y1, x1 = (int(c[k]) for k in ("row0", "column0", "row1", "column1")); q = P[c["picture"]][0][max(0, y0 - 16):y1 + 16, max(0, x0 - 16):x1 + 16]; r = int(c["position"]); q = np.rot90(q, r % 4); A.append((f"{i + 1} {c['picture'][:30]}, position {r}, 1/{c['reduced']}", u8(q[:, ::-1] if r > 3 else q)))
sheet(A, "candidates.png"); A = []
for l in open(HERE + "tilt.txt"):
    n = l[:42].strip()
    for g_, k, wn, sc, deg, y, x in re.findall(r"by (\S+): 1/(\d) window (\d+) score (\S+) turned (\d+), row (\d+) column (\d+)", l):
        if float(g_) < .8: continue
        k, wn, deg, y, x = map(int, (k, wn, deg, y, x)); T = torch.from_numpy(P[n][0] / 255).permute(2, 0, 1).to(dev); T = shrink(T[None], 2)[0] if P[n][0].size > 6e6 else T; T = torch.rot90(tilt(T, deg % 90), deg // 90, (1, 2))[:, max(0, y - 12):y + 8 * k + 12, max(0, x - 12):x + wn * k + 12]; A.append((f"{n[:30]}, turned {deg}, 1/{k}, by {g_}", u8(T.permute(1, 2, 0).cpu().numpy() * 255)))
sheet(A, "tilt.png")
