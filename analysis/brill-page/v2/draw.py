"""Four pictures of the BRILL page. From the project folder: nice PYTHON -B analysis/brill-page/v2/draw.py
whole.jpg, sources.png (the top 56 rows by where each pixel is known from), witnesses.png, dots.png"""
import gzip, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont
BG, INK, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#338ced", "#e76624"; O = "analysis/brill-page/v2/"
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": BG})
posted = Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB")
# 1. the whole picture, true size, with a scale of rows at the left
f = ImageFont.truetype("/usr/share/fonts/noto/NotoSans-Regular.ttf", 32)
I = Image.new("RGB", (1130, 1000), BG); I.paste(posted, (130, 0)); d = ImageDraw.Draw(I)
for y0, y1, c in ((0, 30, BLUE), (30, 160, ORANGE), (160, 1000, "#77777a")): d.rectangle((106, y0, 120, y1 - 2), fill=c)
for y, t, c in ((14, "30", BLUE), (143, "160", ORANGE), (980, "1000", INK)): d.text((96, y), t, fill=c, font=f, anchor="rm")
I.save(O + "whole-first.jpg", quality=92)
# 2. the top 56 rows: held clips, 2016 videos that hold the lost colours, the picture of 2022
z = np.load("analysis/layout/tab.npz", allow_pickle=True); s = z["season"] == 99; h = np.load("analysis/brill-page/last-hundred.npz")
a = np.zeros((56000, 3)); a[z["num"][s]] = z["rgb"][s]; a[h["number"]] = h["rgb"]; b = a.copy()
for l in gzip.open("analysis/lost-frames/lost-frames.tsv.gz", "rt"):
    if l[0].isdigit(): l = l.split("\t"); b[int(l[0])] = [float(v) for v in l[3:6]]
print("known from videos of 2016, of 0 to 49,999:", int((b[:50000].sum(1) > 0).sum()), "; of 29,274 to 40,220:", int((b[29274:40221].sum(1) > 0).sum()))
fig = plt.figure(figsize=(10, 10))
for y, p, t in ((.7, a, "The short videos held"), (.36, b, "With colors from BRILL 49999 and BRINE"), (.02, np.asarray(posted)[:56].reshape(-1, 3), "The picture posted in 2022")):
    x = fig.add_axes([0, y, 1, .24]); x.imshow((p.reshape(56, 1000, 3) / 255).clip(0, 1), interpolation="nearest", aspect="auto"); x.axis("off"); x.set_title(t, loc="left", fontsize=27, pad=9)
    if p is a:
        for yy, w in ((34.7, "29274 to 40220: videos lost"), (44.5, "40221 to 49998: no single video known")): x.text(500, yy, w, ha="center", va="center", fontsize=25)
        x.text(125, 52.3, "50000 to 50099", va="center", fontsize=25); x.plot([0, 219, 219, 999], [40.5, 40.5, 39.5, 39.5], color="#a5a5a2", lw=2, ls="--")
fig.savefig(O + "sources.png", dpi=100); plt.close()
# 3. two lost videos in screenshots of 2016 and in the long BRILL 49999; tiles from analysis/lost-frames/lost-dots-witnesses.png
S = Image.open("analysis/lost-frames/lost-dots-witnesses.png").convert("RGB"); I = Image.new("RGB", (1000, 1100), BG); d = ImageDraw.Draw(I); f = ImageFont.truetype("/usr/share/fonts/noto/NotoSans-Regular.ttf", 36)
for j, (n, k) in enumerate(((40182, 1), (40208, 2))):
    for i, (y, t) in enumerate(((44, "screenshot"), (308, "BRILL 49999"))):
        I.paste(S.crop((184 + 264 * k, y, 434 + 264 * k, y + 250)).resize((490, 490), 0).point(lambda v: min(255, int(v * 1.5))), (j * 510, 55 + i * 552)); d.text((j * 510 + 2, 24 + i * 552), f"{n}, {t}", fill=INK, font=f, anchor="lm")
I.save(O + "witnesses-first.png")
# 4. dots found in each video, files from 21002 on, against ten random dots drawn and compressed (analysis/brill-dots/number-late.txt, "SIMULATED -rgb", 1,500 videos)
q = np.load("analysis/brill-dots/dots.npz"); late = np.load("analysis/brill-dots/dots.npz")["num"] >= 21002
R = [0, 0, 0, 0, .1, .5, 2.1, 6.7, 16.8, 31.1, 42.6, 0, 0]; M = [0, 0, 0, 0, .1, .4, 3.2, 7.5, 15.8, 33.0, 39.3, .6, .1]; r = np.arange(4, 13)
print("late files:", late.sum(), "; middle count in the file of all:", np.median(q["count"][late]))
fig, x = plt.subplots(figsize=(10, 5.4), layout="constrained"); x.bar(r - .2, R[4:], .4, color=BLUE, label="8,238 BRILL videos"); x.bar(r + .2, M[4:], .4, color=ORANGE, label="Drawn with ten random dots")
x.set(xlabel="Dots found in a video", ylabel="Per cent of videos", xticks=r); x.legend(frameon=False, loc="upper left", fontsize=25); x.set_ylim(0, 70); x.tick_params(length=0); fig.savefig(O + "dots.png", dpi=100)
