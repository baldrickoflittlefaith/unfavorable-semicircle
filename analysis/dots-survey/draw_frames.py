"""Real frames from accepted and disputed videos, enlarged, to compare their dots. Frames are picked at random (seed 1) among plain ones of middling brightness (90 to 170), one from each of three random places in the video.
From the project folder: nice python3 -B analysis/dots-survey/draw_frames.py"""
import glob, subprocess, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
T = "archive-org/unfavorablesemicircle_201912/"; one = lambda *g: next(f for q in g for f in sorted(glob.glob(q, recursive=True)))
A = [("FEND, May 2016", one(T + "youtube2/*FEND*")), ("SLIM, Oct 2016", one(T + "youtube2/*SLIM*")), ("LOCUS, Nov 2016", one(T + "youtube2/*LOCUS*")), ("STEM, Dec 2016", one("one-offs/**/*STEM*")), ("CULLET, June 2017", one("one-offs/ot-channel/*CULLET*"))]
D = [("PORT, Dec 2017", one("**/*♐PORT*.webm", "**/*PORT*.mp4")), ("RUN, Jan 2018", one("**/*♐RUN*.mp4", "**/*♐RUN*.webm")), ("COEF, Mar 2018", one("**/*COEF*.webm", "**/*COEF*.mp4")), ("CFO, Aug 2018", one("**/*♐CFO*.mp4", "**/*♐CFO*.webm")), ("FORM, Dec 2019", one("**/FORM series/*"))]
rng = np.random.default_rng(1)
def frames(f):
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout); out = []
    while len(out) < 3:
        b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(rng.uniform(.02, .97) * d), "-i", f, "-map", "0:v:0", "-frames:v", "150", "-vf", "scale=50:50:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
        F = np.frombuffer(b[:len(b) // 7500 * 7500], np.uint8).reshape(-1, 50, 50, 3); y = F.astype(float) @ (.299, .587, .114); m = np.median(y, (1, 2)); ok = np.flatnonzero((m >= 90) & (m <= 170) & ((np.abs(y - m[:, None, None]) < 12).mean((1, 2)) > .97))
        if len(ok): out.append(F[rng.choice(ok)])
    return out
BG, INK, OR = "#0c0c0c", "#f3f3f1", "#e76624"; plt.rcParams.update({"font.family": "Noto Sans", "figure.facecolor": BG, "savefig.facecolor": BG, "text.color": INK})
fig = plt.figure(figsize=(10, 17.2)); H = 17.2
for c, (title, V, col) in enumerate((("Accepted", A, INK), ("Disputed", D, OR))):
    X = .02 + c * .5; fig.text(X, 1 - .35 / H, title, fontsize=30, color=col, va="center")
    for r, (n, f) in enumerate(V):
        top = .75 + r * 3.28; fig.text(X, 1 - (top + .2) / H, n, fontsize=23, va="center"); fr = frames(f); print(n, f.split("/")[-1])
        for k, (w, h, x, y) in enumerate(((2.75, 2.75, 0, 0), (1.72, 1.34, 2.82, 0), (1.72, 1.34, 2.82, 1.41))):
            im = fr[k] if k == 0 else fr[k][:39]; ax = fig.add_axes([X + x / 10, 1 - (top + .42 + y + h) / H, w / 10, h / H]); ax.imshow(im, interpolation="nearest"); ax.axis("off")
fig.savefig("analysis/dots-survey/frames.png", dpi=100)
