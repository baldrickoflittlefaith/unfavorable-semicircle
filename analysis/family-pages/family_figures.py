"""Drawings for the pages of the LOCK and BRILL families.   nice PYTHON -B analysis/family-pages/family_figures.py   (from the project's top folder)"""
import sys, glob, subprocess; sys.path.insert(0, "analysis/diagrams-sound")
from look import *; from PIL import Image; OUT = "analysis/family-pages/"
# DELOCK in REDLOC: the drawing of analysis/families/lock-links/sound_picture.py, in the site's dark colours. Greys are turned over, the orange dots are kept
a = np.asarray(Image.open("analysis/families/lock-links/redloc-delock.png").convert("RGB")).astype(float); sat = a.max(2) - a.min(2) > 60; b = 12 + (255 - a) * (243 - 12) / 255; b[sat] = a[sat]; Image.fromarray(b.astype(np.uint8)).save(OUT + "redloc-delock-dark.png")
# BRILL B, first frame, enlarged
r = subprocess.run(["ffmpeg", "-v", "error", "-i", glob.glob("one-offs/first-channel/*BRILL B*")[0], "-frames:v", "1", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout; Image.fromarray(np.frombuffer(r, np.uint8).reshape(50, 50, 3)).resize((700, 700), 0).save(OUT + "brill-b-frame.png")
# N* BRILL against BRILL and the 2022 picture: the first five rows of 1,000, in four pieces of 250 so that they can be seen
z = np.load("analysis/layout/tab.npz", allow_pickle=True); w = z["season"] == 99; B = np.zeros((5000, 3)); B[:] = (231, 102, 36)
for n, c in zip(z["num"][w], z["rgb"][w]):
    if n < 5000: B[n] = c
N = np.fromfile("viewer/composites/one-offs/n-brill.rgb", np.uint8).reshape(-1, 3); N = N[((np.arange(5000) + .5) * 5 * len(N) / 25007).astype(int)]
P = np.asarray(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB")).reshape(-1, 3)[:5000]
f, ax = plt.subplots(3, 1, figsize=(20, 5.4)); f.subplots_adjust(.01, .01, .99, .9, hspace=.75); s = slice(600, 850)
for q, d, t in zip(ax, (B, N, P), ("BRILL, one pixel a video; missing videos orange", "N* BRILL, one pixel for each five seconds", "The picture posted in 2022")): q.imshow(d.reshape(5, 1000, 3)[:, s].astype(np.uint8), interpolation="nearest", aspect="auto"); bare(q); q.set_title(t, loc="left", fontsize=26)
f.savefig(OUT + "n-brill-rows.png", dpi=70)
# CRIMP: movement and loudness
p = glob.glob("one-offs/second-channel/*CRIMP*")[0]; r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-pix_fmt", "gray", "-fps_mode", "passthrough", "-f", "rawvideo", "-"], capture_output=True).stdout; q = np.frombuffer(r, np.uint8).reshape(-1, 50, 50).astype(int); mv = np.r_[0, abs(np.diff(q, axis=0)).mean((1, 2))]; x = sound(p, 0, 91)
f, ax = plt.subplots(3, 1, figsize=(20, 10.5), sharex=True); f.subplots_adjust(.02, .07, .985, .94, hspace=.35); t = np.arange(len(mv)) / 30
ax[0].vlines(t, 0, mv, color=ORANGE, lw=1.6); ax[0].set_title("Change of the picture from each frame to the next", loc="left", fontsize=26)
for i, n in ((0, "Left channel"), (1, "Right channel")): wave(ax[i + 1], x[i], 0, len(x[i]) / 44100, BLUE); ax[i + 1].set_title(n, loc="left", fontsize=26)
for q in ax: q.set_yticks([]); q.set_xlim(0, 90); [q.spines[s].set_visible(False) for s in ("top", "right", "left")]
ax[2].set_xticks(range(0, 91, 15), [f"{v // 60}:{v % 60:02d}" for v in range(0, 91, 15)]); f.savefig(OUT + "crimp-together.png", dpi=70)
