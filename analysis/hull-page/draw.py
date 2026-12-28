"""draw.py : figures and clips for the wiki page HULL, and steps.txt (one word followed from bytes to sound; the tones of two pieces added by this project).
Run from the project folder: OMP_NUM_THREADS=1 nice PYTHON -B analysis/hull-page/draw.py   (numpy, matplotlib, Pillow; ffmpeg). The clips are at 0.2 of the volume."""
import sys; sys.path[:0] = ["analysis/hull-page", "analysis/shorter-pages"]
from measure import *; from kit import sheet, put, words, DIM, ORANGE, BLUE, INK, BG
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
OUT = "analysis/hull-page/"; CM = LinearSegmentedColormap.from_list("b", [BG, "#0d2c55", "#1757ac", "#338ced", "#9dc8f7", "#ffffff"]); log = open(OUT + "steps.txt", "w"); say = lambda *a: (print(*a), print(*a, file=log))
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": "#555555", "axes.spines.top": False, "axes.spines.right": False})
P = picture()[..., 0]; x = sound()[:, 0]
# 1. frames
N = [20, 200, 360, 395, 420, 440, 467, 500, 560, 600]; im, d = sheet(4 * 200 + 2 * 60 + 20)
for k, f in enumerate(N): X, Y = k % 5 * 202, k // 5 * 470; words(d, X, Y + 38, f"{f / 30:.1f} s", DIM, 34); put(im, P[f], X, Y + 50, 192, 192); put(im, np.where(P[f] > 76, 255, 0), X, Y + 250, 192, 192)
im.save(OUT + "frames.png", optimize=True)
# 2. the whole sound
n, h = 1024, 200; y = np.r_[np.zeros(n // 2), x - np.median(x), np.zeros(n)]; G = np.array([np.abs(np.fft.rfft(y[i:i + n] * np.hanning(n)))[:60] for i in range(0, len(x), h)]).T * 4 / n
fig, a = plt.subplots(figsize=(10, 6.6), layout="constrained"); a.imshow(20 * np.log10(G + 1e-6), origin="lower", aspect="auto", cmap=CM, vmin=-62, vmax=-12, extent=(0, len(x) / FS, -FS / n / 2, 59.5 * FS / n)); a.set_xlim(0, 20.34); a.set_ylim(0, 2950); a.set_yticks([0, 915, 1830], ["0", "915", "1,830 Hz"]); a.set_xticks(range(0, 21, 4), [f"0:{s:02d}" for s in range(0, 21, 4)]); a.tick_params(length=0)
a.axhline(915, color=INK, lw=1.2, ls=(0, (4, 6)))
for s, e, Y, c, t in ((.12, .79, 2620, INK, "1"), (.8, 15.9, 2620, BLUE, "2   first piece"), (12.14, 20.33, 2230, ORANGE, "3   second piece")): a.plot([s, e], [Y, Y], color=c, lw=7, solid_capstyle="butt"); a.text(s if t != "1" else .1, Y + 50, t if t != "2   first piece" else "   2   first piece, its boxes", color=c, va="bottom", fontsize=25)
fig.savefig(OUT + "sound.png", dpi=100); plt.close(fig)
# 3. the rate
fig, ax = plt.subplots(4, 1, figsize=(10, 12), layout="constrained", height_ratios=[1.5, 1, 1, 1]); a = ax[0]; t0 = 5.912; t = np.arange(int(t0 * FS), int((t0 + .0155) * FS)); a.plot((t / FS - t0) * 1000, x[t], color=BLUE, lw=3); u = np.arange(40); off = .02  # the place of the clock, from measure.txt
tick = (np.ceil(t0 * R - off) + u + off) / R; tick = tick[tick < t0 + .0155]
for q in tick: a.axvline((q - t0) * 1000, color=ORANGE, lw=1.4, alpha=.8)
a.set_xlim(0, 15.5); a.set_ylim(-1.1, 1.1); a.set_yticks([-1, 0, 1], ["−1", "0", "1"]); a.set_xlabel("Milliseconds, from 0:05.91")
for a, (s, e, name) in zip(ax[1:], ((.8, 12.1, "0:00.8 to 0:12.1"), (12.14, 15.9, "0:12.1 to 0:15.9"), (15.9, 20.3, "0:15.9 to 0:20.3"))):
    f, S = tone(x, s, e); w = (f > 300) & (f < 4200); f, S = f[w], S[w]; m = int(150 / (f[1] - f[0])); g = np.arange(0, len(S), m // 2); r = S / np.interp(f, f[g], [np.median(S[max(0, i - m):i + m]) for i in g]); a.plot(f, r, color=BLUE, lw=1); a.set_ylim(0, 36); a.set_xlim(300, 4200); a.set_yticks([0, 15, 30]); a.set_xticks([1000, 1830, 3000, 3659], ["1,000", "1,830", "3,000", "3,659"] if a is ax[3] else []); a.text(340, 26, name, color=DIM)
    for c0 in (R, 2 * R): v = r[abs(f - c0) < 3].max(); a.text(c0 + 40, min(v, 30) - 3 + (4 if v < 8 else 0), f"{v:.1f}", color=ORANGE)
ax[3].set_xlabel("Changes a second"); fig.savefig(OUT + "rate.png", dpi=100); plt.close(fig)
# 4. texts on the sound
def draw(a, s, start, end, g, i0, i1, k0=0):
    z = at_rate(x, start, end); m = played(s, g); i = lay(z, m).argmax(); b = np.frombuffer(s, "u1").astype(float); q = np.arange(len(m)) / 8; hy = lambda v: v / 128 - 1; a.plot(q, hy(z[i:i + len(m)]), color="#8d8d8d", lw=7); a.plot(q, hy(m), color=BLUE, lw=2.4); e = ((b - 128) * g + 128).clip(0, 255)
    a.plot(np.arange(len(b)), hy(e), "o", color=ORANGE, ms=7)
    for k in range(i0, i1): c = s[k]; a.text(k, hy(e[k]) + .07, "␣" if c == 32 else chr(c) if c > 32 else str(c), ha="center", va="bottom", color=ORANGE, fontsize=26 if c > 32 else 20, family="DejaVu Sans" if c == 32 else "Noto Sans")
    a.set_xlim(i0 - .6, i1 - .4); return i, z, m, start + i / 8 / R
fig, ax = plt.subplots(3, 1, figsize=(10, 11.5), layout="constrained")
i, z, m, at = draw(ax[0], PIN, 5.7, 6.1, 1., 0, 22); ax[0].set_ylim(-1.12, .42); ax[0].set_title(f"The joint, at 0:0{at:.2f}", loc="left", fontsize=25)
for a, (p, q) in zip(ax[1:], ((0, 20), (20, 40))): j, z2, m2, at2 = draw(a, NODE2, 18.4, 18.8, 2.85, p, q); a.set_ylim(-1.12, .62)
ax[1].set_title(f"The sentence, at 0:{at2:.2f}", loc="left", fontsize=25)
for a in ax: a.set_xticks([]); a.set_yticks([-1, 0], ["−1", "0"])
fig.savefig(OUT + "texts.png", dpi=100); plt.close(fig)
say("The word K2Node of the joint at %.2f s, left channel\nletter | byte | height, (byte - 128) / 128 | after the sharp filter | in the sound" % at)
for k in range(3, 11): c = PIN[k]; say("%6s | %4d | %6.2f | %6.2f | %6.2f" % (chr(c) if c > 32 else "-", c, c / 128 - 1, m[8 * k] / 128 - 1, z[i + 8 * k] / 128 - 1))
# control: two single stretches of HULL added, each at its own clock
nn = int(3.76 * FS); K2 = next(k for k in range(int(11.8 * FS), int(12.0 * FS)) if abs(k * R / FS - round(k * R / FS)) < .01); i1 = int(4 * FS); A, B = x[i1:i1 + nn], x[i1 + K2:i1 + K2 + nn]
for name, y in (("first piece alone, 4.0 to 7.8 s", A), ("second piece alone, 15.9 to 19.6 s", B), ("both added by this project and cut off at -1", np.clip(A + B, -1, 1)), ("HULL, 12.14 to 15.9 s", x[int(12.14 * FS):int(12.14 * FS) + nn])):
    f, S = tone(y, 0, 3.76); say("%-46s" % name, "  ".join("at %.0f: %.1f times" % (c, S[abs(f - c) < 3].max() / np.median(S[abs(f - c) < 150])) for c in (R, 2 * R)))
for name, s, l in (("start", 0, 3), ("overlap", 10.5, 7), ("sentence", 18, 1.2)): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(s), "-t", str(l), "-i", F, "-vn", "-map_metadata", "-1", "-af", f"highpass=f=20,volume=0.2,afade=t=in:d=0.02,afade=t=out:st={l - .05}:d=0.05", "-b:a", "128k", OUT + name + ".mp3"], check=True)
