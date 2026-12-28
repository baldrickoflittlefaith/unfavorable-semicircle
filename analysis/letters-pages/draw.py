"""Dark versions of five pictures for the pages on the seasons, readable at 700 pixels.
Run from the project folder: nice python3 -B analysis/letters-pages/draw.py
Reads the results and pictures of analysis/original-series/ and analysis/season-times/; nothing is measured again here."""
import ast, csv, re, numpy as np
from PIL import Image, ImageDraw, ImageFont
from matplotlib import font_manager
BG, INK, DIM, BLUE, ORANGE, GREEN = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#338ced", "#e76624", "#00b894"; O = "analysis/letters-pages/"
font = lambda n: ImageFont.truetype(font_manager.findfont("Noto Sans"), n)
def canvas(w, h): im = Image.new("RGB", (w, h), BG); return im, ImageDraw.Draw(im)
V = [r for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "unnamed"]
rgb = lambda r: tuple(int(r[k]) for k in "rgb")
# 1. the opening of 7a over that of 7b, 30 squares to a line would hide the order, so the first 30 of each
S7 = [r for r in V if r["season"] == "7"]; A, B = S7[:270], S7[270:]; p = ast.literal_eval(re.search(r"letters\): (\[.*\])", open("analysis/original-series/parts/restart.txt").read())[1])
n, z = 30, 32; im, d = canvas(20 + n * z, 280); d.text((10, 6), f"7a, April 17: the first {n} videos", INK, font(26)); d.text((10, 236), f"7b, April 18: the first {n} videos", INK, font(26)); m = 0
for i in range(n):
    for y, L in ((46, A), (184, B)): d.rectangle((10 + i * z, y, 9 + i * z + z, y + 45), fill=rgb(L[i]))
for a, b, *_ in p:
    if a <= n and b <= n: d.line((10 + a * z - z / 2, 93, 10 + b * z - z / 2, 183), fill=INK, width=2); m += 1
im.save(O + "season-7-restart.png"); print("lines", m)
# 2. seasons 24 and 25, by listed upload time
L = {r["youtube_id"]: r["upload_time_as_listed"] for r in csv.DictReader(open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv", encoding="utf-8"), delimiter="\t")}
im, d = canvas(1000, 460)
for s, x, t in ((24, 40, "Season 24: six videos"), (25, 540, "Season 25: nine videos")):
    d.text((x, 10), t, INK, font(30))
    for i, r in enumerate(sorted((r for r in V if r["season"] == str(s)), key=lambda r: L[r["youtube_id"]])):
        a, b = x + i % 3 * 130, 60 + i // 3 * 130; c = rgb(r); d.rectangle((a, b, a + 129, b + 129), fill=c); d.text((a + 65, b + 65), r["char"], INK if sum(c) < 380 else BG, font(52), anchor="mm")
im.save(O + "seasons-24-25.png")
# 3. season 17 as posted, with gaps by times and by colours: the panels of analysis/season-times/season17-before-after.png, on dark
src = Image.open("analysis/season-times/season17-before-after.png").convert("RGB"); P = [src.crop((20 + i * 520, 42, 520 + i * 520, src.height - 8)) for i in range(3)]
im, d = canvas(1000, 0 or 1130); xy = ((0, 50), (500, 50), (0, 390))
for q, (x, y), t in zip(P, xy, ("As posted", "Gaps from upload times", "Gaps from colours")):
    a = np.array(q); white = (a == 255).all(2); last = np.flatnonzero(~white.all(1))[-1]; row = np.flatnonzero(white.all(1)); q = q.crop((0, 0, 500, last + 1))
    im.paste(q.resize((480, round(480 * q.height / 500)), 0), (x + 10, y)); d.text((x + 10, y - 42), t, INK, font(28))
bot = max(np.flatnonzero((np.array(im) != 12).any((1, 2)))); im.crop((0, 0, 1000, bot + 12)).save(O + "season-17-gaps.png")
# 4. season 17's score at every width
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 22, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK})
t = open("analysis/season-times/pictures.txt").read(); t = t[t.index("season 17: straightness by width"):t.index("season 16: straightness by width")]
fig, ax = plt.subplots(figsize=(10, 6.4), facecolor=BG, layout="constrained"); ax.set_facecolor(BG)
for name, lab, c, w in (("colours only", "Gaps from colours", BLUE, 4), ("times only", "Gaps from upload times", GREEN, 4), ("as posted", "As posted, no gaps", ORANGE, 4)):
    q = re.search(name + r": best.*\n(.*)", t)[1]; v = [(int(a), float(b)) for a, b in re.findall(r"(\d+):[-\d.]+/[-\d.]+/([-\d.]+)", q)]; ax.plot(*zip(*v), color=c, lw=w); print(name, len(v), v[0], v[-1])
    k = {"colours only": (108, .63), "times only": (107, .16), "as posted": (102, .24)}[name]; ax.text(*k, lab, color=c, fontsize=22)
ax.set_xlim(85, 120); ax.set_ylim(-.15, .7); ax.grid(axis="y", color="#2b2b2e"); ax.set_xlabel("Row width tried, in videos"); ax.set_ylabel("Score"); ax.tick_params(length=0); [x.set_visible(False) for x in ax.spines.values()]
fig.savefig(O + "season-17-widths.png", dpi=100)
# 5. season 7b at three widths: the panels of analysis/original-series/merge/season-7-three-widths.png, on dark
src = Image.open("analysis/original-series/merge/season-7-three-widths.png").convert("RGB"); a = np.array(src); top = 28
ink = ~(a[60:] == 255).all((0, 2)); e = np.flatnonzero(np.diff(np.r_[0, ink.astype(int), 0])); print("panels", e)
im, d = canvas(1000, 1200); y = 50; x = 10; hh = 0
for (l, r), t in zip(e.reshape(-1, 2), ("100 wide", "110 wide", "130 wide")):
    q = src.crop((l, 0, r, src.height)); b = np.array(q); f = np.flatnonzero((b[top - 4:] != 255).any(2).mean(1) > .5) + top - 4; q = q.crop((0, f[0], q.width, f[-1] + 1))
    q = q.resize((q.width * 4 // 5, q.height * 4 // 5), 0)
    if x + q.width > 990: x, y = 10, y + 60 + hh
    d.text((x, y - 42), t, INK, font(28)); im.paste(q, (x, y)); x += q.width + 20; hh = max(hh, q.height)
im.crop((0, 0, 1000, y + hh + 12)).save(O + "season-7-widths.png")
