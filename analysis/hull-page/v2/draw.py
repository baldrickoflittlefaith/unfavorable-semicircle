"""v2/draw.py : the drawings sound.png, rate.png and texts.png again with larger letters that do not lie on the curves, and pieces.png, new. Changed from ../draw.py, which still makes frames.png, steps.txt and the clips.
Run from the project folder: OMP_NUM_THREADS=1 nice PYTHON -B analysis/hull-page/v2/draw.py   (numpy, matplotlib, Pillow; ffmpeg). pieces.png reads second_piece.txt and overlap.txt."""
import sys; sys.path[:0] = ["analysis/hull-page", "analysis/shorter-pages"]
from measure import *; from kit import sheet, put, words, DIM, ORANGE, BLUE, INK, BG
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
OUT = "analysis/hull-page/v2/"; CM = LinearSegmentedColormap.from_list("b", [BG, "#0d2c55", "#1757ac", "#338ced", "#9dc8f7", "#ffffff"]); import re
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 27, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": "#555555", "axes.spines.top": False, "axes.spines.right": False})
x = sound()[:, 0]
# 2. the whole sound
n, h = 1024, 200; y = np.r_[np.zeros(n // 2), x - np.median(x), np.zeros(n)]; G = np.array([np.abs(np.fft.rfft(y[i:i + n] * np.hanning(n)))[:60] for i in range(0, len(x), h)]).T * 4 / n
fig, a = plt.subplots(figsize=(10, 6.6), layout="constrained"); a.imshow(20 * np.log10(G + 1e-6), origin="lower", aspect="auto", cmap=CM, vmin=-62, vmax=-12, extent=(0, len(x) / FS, -FS / n / 2, 59.5 * FS / n)); a.set_xlim(0, 20.34); a.set_ylim(0, 2950); a.set_yticks([0, 915, 1830], ["", "915", "1,830 Hz"]); a.set_xticks(range(0, 21, 4), [f"0:{s:02d}" for s in range(0, 21, 4)]); a.tick_params(length=0)
a.axhline(915, color=INK, lw=1.2, ls=(0, (4, 6)))
for s, e, Y, c, t in ((.12, .79, 2620, INK, "1"), (.8, 15.9, 2620, BLUE, "2   first piece"), (12.14, 20.33, 2230, ORANGE, "3   second piece")): a.plot([s, e], [Y, Y], color=c, lw=7, solid_capstyle="butt"); a.text(s if t != "1" else .1, Y + 50, t if t != "2   first piece" else "   2   first piece: boxes", color=c, va="bottom", fontsize=28)
fig.savefig(OUT + "sound.png", dpi=100); plt.close(fig)
# 3. the rate
fig, ax = plt.subplots(4, 1, figsize=(10, 12), layout="constrained", height_ratios=[1.5, 1, 1, 1]); a = ax[0]; t0 = 5.912; t = np.arange(int(t0 * FS), int((t0 + .0155) * FS)); a.plot((t / FS - t0) * 1000, x[t], color=BLUE, lw=3); u = np.arange(40); off = .02  # the place of the clock, from measure.txt
tick = (np.ceil(t0 * R - off) + u + off) / R; tick = tick[tick < t0 + .0155]
for q in tick: a.axvline((q - t0) * 1000, color=ORANGE, lw=1.4, alpha=.8)
a.set_xlim(0, 15.5); a.set_ylim(-1.1, 1.1); a.set_yticks([-1, 0, 1], ["−1", "0", "1"]); a.set_xlabel("Milliseconds, from 0:05.91")
for a, (s, e, name) in zip(ax[1:], ((.8, 12.1, "0:00.8 to 0:12.1"), (12.14, 15.9, "0:12.1 to 0:15.9"), (15.9, 20.3, "0:15.9 to 0:20.3"))):
    f, S = tone(x, s, e); w = (f > 300) & (f < 4200); f, S = f[w], S[w]; m = int(150 / (f[1] - f[0])); g = np.arange(0, len(S), m // 2); r = S / np.interp(f, f[g], [np.median(S[max(0, i - m):i + m]) for i in g]); a.plot(f, r, color=BLUE, lw=1); a.set_ylim(0, 48); a.set_xlim(300, 4200); a.set_yticks([0, 15, 30]); a.set_xticks([1000, 1830, 3000, 3659], ["1,000", "1,830", "3,000", "3,659"] if a is ax[3] else []); a.text(560, 38, name, color=INK)
    for c0 in (R, 2 * R): v = r[abs(f - c0) < 3].max(); a.text(c0 + (45 if c0 == R else 0), max(v, 11) - 3 if c0 == R else max(v, 9) + 3, f"{v:.1f}", color=ORANGE, ha="left" if c0 == R else "center")
ax[3].set_xlabel("Changes a second"); fig.savefig(OUT + "rate.png", dpi=100); plt.close(fig)
# 4. texts on the sound
def draw(a, s, start, end, g, i0, i1, top):
    z = at_rate(x, start, end); m = played(s, g); i = lay(z, m).argmax(); b = np.frombuffer(s, "u1").astype(float); q = np.arange(len(m)) / 8; hy = lambda v: v / 128 - 1; a.plot(q, hy(z[i:i + len(m)]), color="#8d8d8d", lw=7); a.plot(q, hy(m), color=BLUE, lw=2.4); e = ((b - 128) * g + 128).clip(0, 255)
    a.plot(np.arange(len(b)), hy(e), "o", color=ORANGE, ms=7)
    for k in range(i0, i1): c = s[k]; a.text(k, top, "␣" if c == 32 else chr(c) if c > 32 else str(c), ha="center", va="bottom", color=ORANGE, fontsize=31 if c > 32 else 27, family="DejaVu Sans" if c == 32 else "Noto Sans")
    a.set_xlim(i0 - .6, i1 - .4); return i, z, m, start + i / 8 / R
fig, ax = plt.subplots(3, 1, figsize=(10, 11.5), layout="constrained")
i, z, m, at = draw(ax[0], PIN, 5.7, 6.1, 1., 0, 22, .22); ax[0].set_ylim(-1.12, .5); ax[0].set_title(f"The joint, at 0:0{at:.2f}", loc="left", fontsize=28)
for a, (p, q) in zip(ax[1:], ((0, 20), (20, 40))): j, z2, m2, at2 = draw(a, NODE2, 18.4, 18.8, 2.85, p, q, .42); a.set_ylim(-1.12, .85)
ax[1].set_title(f"The sentence, at 0:{at2:.2f}", loc="left", fontsize=28)
for a in ax: a.set_xticks([]); a.set_yticks([-1, 0], ["−1", "0"])
fig.savefig(OUT + "texts.png", dpi=100); plt.close(fig)
# 5. where the two pieces stand in the file of 150399
T = open(OUT + "overlap.txt").read(); L = [[tuple(map(float, q.split(": "))) for q in l.split("seconds: ")[1].split(", ")] for l in T.split("\n") if "quarter" in l]; C = [float(v) for v in re.search(r"0:00.12 at (\d+), 0:12.14 at (\d+), 0:15.9 at (\d+) \| second piece: 0:12.14 at (\d+), 0:15.9 at (\d+), 0:20.33 at (\d+)", open(OUT + "second_piece.txt").read()).groups()]
fig, (a, b, c) = plt.subplots(3, 1, figsize=(10, 12), layout="constrained", height_ratios=[1, 1.05, 1.3])
for q, S, tt, tl, name in ((a, ((.12, 15.9), (12.14, 20.33)), (0, 5, 10, 15, 20), ["0:00", "0:05", "0:10", "0:15", "0:20"], "In the sound of HULL"), (b, ((C[0], C[2]), (C[3], C[5])), (220000, 235000, 250000, 260544), ["220,000", "235,000", "250,000", "end"], "In the file, by number of byte")):
    for y, (s0, e0), k, t in zip((1, 0), S, (BLUE, ORANGE), ("first piece", "second piece")): q.barh(y, e0 - s0, left=s0, height=.7, color=k); q.text((s0 + e0) / 2, y, t, ha="center", va="center", color="#0c0c0c", fontsize=28)
    q.set_title(name, loc="left", fontsize=28); q.set_yticks([]); q.set_xticks(tt); q.set_xticklabels(tl); q.set_ylim(-.5, 1.5); q.spines["left"].set_visible(False)
a.set_xlim(0, 20.4); b.set_xlim(217500, 262200)
for l, k in zip(L, (BLUE, ORANGE)): c.plot([t + .125 for t, _ in l], [v for _, v in l], color=k, lw=5)
c.set_title("Likeness at these places, 0:11 to 0:17", loc="left", fontsize=28); c.set_xlim(11, 17.25); c.set_ylim(-.2, 1); c.set_yticks([0, .5, 1], ["0", "0.5", "1"]); c.set_xticks([12.14, 15.9], ["0:12.1", "0:15.9"]); [c.axvline(v, color="#666666", lw=2, ls=(0, (4, 4))) for v in (12.14, 15.9)]
fig.savefig(OUT + "pieces.png", dpi=100); plt.close(fig)
