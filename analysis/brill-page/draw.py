"""The four pictures on the BRILL page. Run from the project folder, after measure.py:
nice python3 -B analysis/brill-page/draw.py
Makes videos-to-pixels.png, whole.jpg, rows.png and sounds.png. Colours of saved videos come from analysis/layout/tab.npz and last-hundred.npz."""
import csv, glob, subprocess, collections as C, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#338ced", "#e76624"; O = "analysis/brill-page/"
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 21, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": DIM, "axes.edgecolor": BG})
z = np.load("analysis/layout/tab.npz", allow_pickle=True); s = z["season"] == 99; hundred = np.load(O + "last-hundred.npz")
ours = np.zeros((56000, 3)); ours[z["num"][s]] = z["rgb"][s]; ours[hundred["number"]] = hundred["rgb"]; ours = (ours.clip(0, 255) / 255).reshape(56, 1000, 3)
posted = np.asarray(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB"))[:56] / 255

# 1. Eight videos, their eight pixels, and where those sit in the picture
FIRST, N = 28546, 8; r, c = divmod(FIRST, 1000); left, wide, top, tall = c - 36, 80, r - 27, 28
fig = plt.figure(figsize=(10, 8.6)); u = .975 / N
for k in range(N):
    a = fig.add_axes([.0125 + k * u, .835, u * .93, u * .93 * 10 / 8.6]); a.axis("off")
    f = glob.glob(f"archive-org/first-channel-clips/brill/♐BRILL {FIRST+k}-*.mp4")[0]
    a.imshow(np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", "1", "-i", f, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(50, 50, 3), interpolation="nearest")
    a.set_title(f"{FIRST+k}", fontsize=17, color=DIM, pad=5)
a = fig.add_axes([.0125, .66, .975, .1]); a.imshow(ours[r:r+1, c:c+N], interpolation="nearest", aspect="auto"); a.axis("off"); a.set_xlim(-.5, N - .5)
for k in range(1, N): a.axvline(k - .5, color=BG, lw=5)
fig.text(.0125, .777, "Each video becomes one pixel of its main color", fontsize=22)
fig.text(.0125, .606, f"Those {N} pixels, boxed, in row {r+1} of the picture", fontsize=22)
a = fig.add_axes([.0125, .01, .975, .58]); a.imshow(ours[top:top+tall, left:left+wide], interpolation="nearest", aspect="auto"); a.axis("off")
a.add_patch(plt.Rectangle((c - left - .5, r - top - .5), N, 1, fill=False, ec=ORANGE, lw=4, clip_on=False)); fig.savefig(O + "videos-to-pixels.png", dpi=100); plt.close()

# 2. The top 56 rows: from single videos, and in the picture posted in 2022
fig = plt.figure(figsize=(10, 11.6))
for y, pic, t in ((.52, ours, "From the single videos held"), (.02, posted, "The same rows of the picture posted in 2022")):
    a = fig.add_axes([.0125, y, .975, .435]); a.imshow(pic, interpolation="nearest", aspect="auto"); a.axis("off"); a.set_title(t, loc="left", fontsize=23, pad=9)
    if pic is ours:
        a.text(500, 34.7, "29274 to 40220: posted, then lost with the channel", ha="center", va="center", fontsize=20); a.text(500, 45, "40221 to 49998: no single videos known", ha="center", va="center", fontsize=20)
        a.plot([0, 219, 219, 999], [40.5, 40.5, 39.5, 39.5], color=DIM, lw=1.5, ls="--"); a.text(125, 51.4, "50000 to 50099, the last hundred", va="center", fontsize=20)
    else:
        for q in (29.5, 49.5): a.axhline(q, color=ORANGE, lw=1.5, ls="--")
fig.savefig(O + "rows.png", dpi=100); plt.close()

# 3. How often each sound is used
n = C.Counter(r["char"] for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "brill"); K = [*"ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", "ABC"]
fig, a = plt.subplots(figsize=(10, 4.6), layout="constrained"); a.axhspan(701, 878, color="#26303b", lw=0); a.bar(range(37), [n[k] for k in K], color=BLUE, width=.78); a.set_xticks(range(37), [*K[:36], "*"], fontsize=17)
a.axhline(701, color=INK, lw=1.2, ls="--"); a.axhline(878, color=INK, lw=1.2, ls="--"); a.set_yticks([0, 200, 400, 600, 800]); a.tick_params(length=0); a.set_xlim(-.6, 36.6); a.set_ylim(0, 960); a.set_title("Videos that use each sound, out of 29,158", loc="left", fontsize=22); fig.savefig(O + "sounds.png", dpi=100); plt.close()

# 4. The whole picture posted in 2022, with the part the videos show
fig = plt.figure(figsize=(10, 10.6)); a = fig.add_axes([.01, .005, .98, .98 * 10 / 10.6]); a.imshow(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg")); a.axis("off")
a.axhline(29.5, color=ORANGE, lw=2.5); a.axhline(49.5, color=ORANGE, lw=2.5, ls="--"); fig.text(.01, .955, "Above the solid line: the single videos held. Dashed: row 50", fontsize=21); fig.savefig(O + "whole.jpg", dpi=100, pil_kwargs={"quality": 88})
