"""Pictures of the BRILL page, second form, after a fresh reader. From the project folder: nice PYTHON -B analysis/brill-page/v2/draw2.py
whole.jpg, pixels.png, rows.png, witnesses.png, frames.png"""
import glob, gzip, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
BG, INK, BLUE, ORANGE = (12, 12, 12), "#f3f3f1", "#5aa9ff", "#ff8a3d"; O = "analysis/brill-page/v2/"
F = lambda s: ImageFont.truetype("/usr/share/fonts/noto/NotoSans-Regular.ttf", s)
posted = Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB")
z = np.load("analysis/layout/tab.npz", allow_pickle=True); s = z["season"] == 99
a = np.full((50000, 3), -1.); a[z["num"][s]] = z["rgb"][s]; b = a.copy()
for l in gzip.open("analysis/lost-frames/lost-frames.tsv.gz", "rt"):
    if l[0].isdigit(): l = l.split("\t"); b[int(l[0])] = [float(v) for v in l[3:6]]
def clip(n): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", "1", "-i", glob.glob(f"archive-org/first-channel-clips/brill/♐BRILL {n}-*.mp4")[0], "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE).stdout, np.uint8).reshape(50, 50, 3)
big = lambda x, w, h: Image.fromarray(x.clip(0, 255).astype(np.uint8)).resize((w, h), 0)
# whole picture with a scale of rows
I = Image.new("RGB", (1190, 1000), BG); I.paste(posted, (190, 0)); d = ImageDraw.Draw(I)
for y0, y1, c in ((0, 30, BLUE), (30, 160, ORANGE), (160, 1000, "#8a8a8d")): d.rectangle((166, y0, 180, y1 - 2), fill=c)
for y, t, c in ((18, "row 30", BLUE), (143, "row 160", ORANGE), (978, "row 1000", INK)): d.text((158, y), t, fill=c, font=F(36), anchor="rm")
I.save(O + "whole.jpg", quality=92)
# eight videos and their places, 32 columns by 9 rows
N, r, c = 28546, 28, 546; I = Image.new("RGB", (1000, 790), BG); d = ImageDraw.Draw(I); d.text((0, 22), "Eight videos, numbers 28546 to 28553", fill=INK, font=F(36), anchor="lm")
for k in range(8): I.paste(big(clip(N + k), 118, 118), (k * 126, 50))
d.text((0, 212), "The same eight as pixels in row 29 (boxed)", fill=INK, font=F(36), anchor="lm")
part = a.reshape(50, 1000, 3)[r - 8:r + 1, c - 12:c + 20].copy(); part[part[..., 0] < 0] = 0; I.paste(big(part, 992, 540), (4, 242)); d.rectangle((4 + 12 * 31 - 5, 242 + 480 - 5, 4 + 20 * 31 + 4, 242 + 540 + 4), outline=ORANGE, width=6); I.save(O + "pixels.png")
# rows 1 to 50, columns 401 to 700, three states
W, H, L = 900, 300, 100; I = Image.new("RGB", (1000, 3 * (H + 66)), BG); d = ImageDraw.Draw(I); gap = np.array([52, 60, 104])
P = np.asarray(posted).astype(float).reshape(-1, 3)[:50000]
for i, (p, t) in enumerate(((a, "Short videos held"), (b, "With colors from BRILL 49999 and BRINE"), (P, "Picture posted in 2022"))):
    q = p.copy(); q[q[:, 0] < 0] = gap if i == 0 else 0; y = 58 + i * (H + 66); I.paste(big(q.reshape(50, 1000, 3)[:, 400:700], W, H), (L, y)); d.text((L, y - 28), t, fill=INK, font=F(36), anchor="lm")
    for row in (1, 30, 50): d.text((L - 12, y + (row - .5) * H / 50 + {1: 14, 30: 0, 50: -14}[row]), str(row), fill=INK, font=F(34), anchor="rm")
d.text((L + W / 2, 58 + 29.2 * 6 + 60), "no videos held", fill=INK, font=F(36), anchor="mm"); I.save(O + "rows.png")
# two lost videos: dots of the screenshot, and the same places in the long video
S = Image.open("analysis/lost-frames/lost-dots-witnesses.png").convert("RGB"); I = Image.new("RGB", (1000, 1110), BG); d = ImageDraw.Draw(I)
for j, (n, k) in enumerate(((40182, 1), (40208, 2))):
    T = [np.asarray(S.crop((184 + 264 * k, y, 434 + 264 * k, y + 250)))[2::5, 2::5].astype(float) for y in (44, 308)]; up, low = T
    seen = np.abs(up[..., 2] - up[..., 0]) < 25; g = up.mean(2); m = np.median(g[seen]); h = low.mean(2); mb = np.median(h); dots = [(y, x) for y, x in zip(*np.nonzero(seen & (g > m + 40)))]; both = [(y, x) for y, x in dots if h[y, x] > mb + 20]
    print(n, "dots in the screenshot 40 levels above the ground:", len(dots), "; brighter by 20 at the same place in the long video:", len(both))
    up = up.copy(); up[~seen] = BG; X = j * 510
    for i, t in enumerate(("in a screenshot", "in BRILL 49999")):
        Y = 60 + i * 555; I.paste(big((up, low)[i] * 1.5, 490, 490), (X, Y)); d.text((X, Y - 30), f"{n} {t}", fill=INK, font=F(36), anchor="lm"); d.rectangle((X, Y, X + 489, Y + 489), outline="#5a5a5d", width=2)
        for y, x in both: cx, cy = X + (x + .5) * 9.8, Y + (y + .5) * 9.8; d.ellipse((cx - 24, cy - 24, cx + 24, cy + 24), outline=ORANGE, width=4)
I.save(O + "witnesses.png")
# three frames, large
I = Image.new("RGB", (1000, 370), BG); d = ImageDraw.Draw(I)
for j, n in enumerate((28686, 28551, 29000)): I.paste(big(clip(n), 325, 325), (j * 337, 45)); d.text((j * 337, 20), str(n), fill=INK, font=F(34), anchor="lm")
I.save(O + "frames.png")
