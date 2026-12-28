"""Do the 2 x 2 shapes in the grey strip look like letters of some font on this machine, shrunk to 2 x 2 pixels?
Each font x set of characters x crop x plain or negative gives a cloud of 4-number shapes.  Compared with the strip's groups (weighted by how often they occur) after the best
straight-line match of brightness.  Score = average distance from each strip group to its nearest letter plus from each letter to its nearest group (brightness levels; noise is about 9)."""
import numpy as np, subprocess, sys, string
from PIL import Image, ImageDraw, ImageFont
T = sys.argv[1]; C = np.load(T + "/cen.npy"); c = np.load(T + "/cells.npy")[:, 1:9].reshape(-1, 4); d = ((c[:, None] - C[None]) ** 2).sum(-1); w = np.bincount(d.argmin(1), minlength=len(C)) / len(c)
SETS = {"digits": string.digits, "hex": "0123456789abcdef", "HEX": "0123456789ABCDEF", "upper": string.ascii_uppercase, "lower": string.ascii_lowercase, "upper+digits": string.ascii_uppercase + string.digits, "lower+digits": string.ascii_lowercase + string.digits, "letters": string.ascii_letters, "letters+digits": string.ascii_letters + string.digits, "printable": string.printable[:94], "accented Latin-1": "".join(map(chr, range(192, 256)))}
allch = "".join(sorted(set("".join(SETS.values())))); fonts = sorted(set(subprocess.run(["fc-list", ":", "file"], capture_output=True, text=True).stdout.replace(": ", "\n").split("\n")))
fonts = [f.strip().rstrip(":") for f in fonts if f.strip().rstrip(":").lower().endswith((".ttf", ".otf", ".ttc"))]; rows = []; n = 0
for f in fonts:
    try: ft = ImageFont.truetype(f, 48)
    except Exception: continue
    try:
        if ft.getlength("i") != ft.getlength("M") and "sans" not in f.lower() and "arial" not in f.lower() and "verdana" not in f.lower(): continue
        A, B = ft.getmetrics(); g = {}
        for ch in allch:
            W = max(1, int(round(ft.getlength(ch)))); im = Image.new("L", (W, A + B)); ImageDraw.Draw(im).text((0, 0), ch, 255, font=ft); g[ch] = im
        top = ft.getbbox("H")[1]; base = ft.getbbox("H")[3]
    except Exception: continue
    for crop, (t, b) in {"line": (0, A + B), "capitals": (top, base), "to descender": (top, A + B), "ascent": (0, base)}.items():
        G = {ch: np.asarray(im.crop((0, t, im.width, max(b, t + 2))).resize((2, 2), Image.BOX), float).ravel() for ch, im in g.items()}
        for s, chars in SETS.items():
            V = np.array([G[ch] for ch in chars])
            for neg in (1, -1):
                n += 1; k = neg * np.sqrt((w @ (C - w @ C) ** 2).sum() / max(V.var(0).sum(), 1e-6)); off = (w @ C).mean() - k * V.mean(); D = np.sqrt((((V * k + off)[:, None] - C[None]) ** 2).sum(-1)); rows.append((w @ D.min(0) + D.min(1).mean(), f.split("/")[-1], s, crop, "plain" if neg > 0 else "negative"))
rows.sort(); print(n, "combinations,", len({r[1] for r in rows}), "fonts. Best (0 to 15 would be a match; noise alone gives about 10):")
for r in rows[:15]: print(f"{r[0]:.1f}", *r[1:], sep="  ")
print("median", round(rows[len(rows) // 2][0], 1))
