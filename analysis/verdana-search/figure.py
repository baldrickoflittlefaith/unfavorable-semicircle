"""The places found, each above the drawing of what the program read there.   PY -B analysis/verdana-search/figure.py     -> verdana-search.png"""
import sys, pickle; sys.path.insert(0, "analysis/verdana-search")
from scan import *
D = pickle.load(open(WORK + "/scan.pkl", "rb")); Z, W = 6, 200; big, small = (ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", k) for k in (24, 19)); im = Image.new("RGB", (W * Z + 40, 1400), "white"); d = ImageDraw.Draw(im); y = 16
def show(m, y): m = np.kron(np.clip(m, 0, 255).astype(np.uint8), np.ones((Z, Z), np.uint8)); im.paste(Image.fromarray(m), (20, y)); return y + m.shape[0] + 8
for title, n, pick in (("HARVEST: found and read without being told the words", "HARVEST top right", lambda q: True), ("GOLDEN: found and read; seven rounds laid together", "GOLDEN, video", lambda q: True), ("BROAD, turned by 180 degrees: highest place that passed the first marks. Not writing", "BROAD", lambda q: q["turn"] == 2 and q["dark"] and q["box"][0] == 384)):
    a = np.load(f"{WORK}/pics/{n}.npy"); q = next(q for q in D[n] if pick(q)); o = reading(a, q); v = turn(views(a)[q["view"]], q["turn"]).nan_to_num().cpu().numpy(); H = table(q["size"], q["style"]).H; c0 = int(o["columns"][0]); v = 255 - v if q["dark"] else v; p = v[max(0, q["y"] - 1):q["y"] + H + 1, max(0, c0 - 3):][:, :W]
    text = o["text"]; first = c0 - step(text[0], q["size"]) // 2 - max(0, c0 - 3); m = drawing(text, q["size"], "outline", 8)[:, 8:] * 255; e = np.zeros((H + 2, W)); b = m[:, max(0, -first):][:, :W - max(0, first)]; e[1:1 + H, max(0, first):max(0, first) + b.shape[1]] = b
    d.text((20, y), title, "black", font=big); y += 34; d.text((20, y), "The picture, " + ("turned, " if q["turn"] else "") + ("dark and light exchanged, " if q["dark"] else "") + f"{W} of its columns, one square is one pixel" + ("" if q["dark"] else ", brightened"), "black", font=small); y = show(p / np.percentile(p, 99) * 255 if not q["dark"] else p, y + 26); t = text; k = 0
    while wide(t, q["size"]) > W: t = t[:-1]
    d.text((20, y), f"Verdana, {q['size']} pixels, outlined. Likeness {o['like']:.2f}. The program read “{t.strip()[:62]}…”", "black", font=small); y = show(e, y + 26)
    if o["period"]: d.text((20, y), f"After laying the rounds of {o['period']} columns together: “{o['folded'].strip()}”", "black", font=small); y += 26
    y += 18
im.crop((0, 0, im.width, y)).save(HERE + "verdana-search.png", optimize=True)
