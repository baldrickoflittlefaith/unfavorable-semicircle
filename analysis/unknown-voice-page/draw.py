"""Pictures and sounds for the wiki page "The unknown voice". Run from the project folder:
  OMP_NUM_THREADS=1 nice python3 -B analysis/unknown-voice-page/draw.py
map.png: the reading and the place of each clip. shared.png: the pause that two clips share. gap.png: the missing pitches. alike.mp3: letters that sound alike, cut from the reading, joined, not cleaned."""
import subprocess, sys, csv, os, collections as C, numpy as np
sys.path.insert(0, "analysis/unknown-voice-page"); from check import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy.signal import spectrogram
BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#8d8d8a", "#5aa9ff", "#ff8a3d"; O = "analysis/unknown-voice-page/"
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": BG})
V = list(csv.DictReader(open("analysis/videos.csv", encoding="utf-8"))); by = C.defaultdict(C.Counter); ex = {}
for v in V:
    if v["series"] == "brill" and len(v["char"]) == 1: by[v["char"]][v["audio_md5"]] += 1; ex.setdefault(v["audio_md5"], v)
P = {}
for c in A:
    a = snd("archive-org/first-channel-clips/brill/" + os.path.basename(ex[by[c].most_common(1)[0][0]]["path"])); i, j = ends(a); k = int(slide(a[i:j], X).argmax()); P[c] = a, k - i, k, k + j - i
print("clip lengths", {c: round((P[c][3] - P[c][2]) / R, 2) for c in A})
fig, ax = plt.subplots(6, 1, figsize=(10, 13.2), layout="constrained")
for r, a in enumerate(ax):
    t0, t1 = r * 10.6 - .1, r * 10.6 + 10.6; i, j = max(0, int(t0 * R)), int(t1 * R); a.plot(np.arange(i, min(j, len(X))) / R, X[i:j] / abs(X).max(), color=DIM, lw=.7); a.set_xlim(t0, t1); a.set_ylim(-1.15, 2.75); a.set_yticks([]); a.set_xticks([])
    for n, c in enumerate(A):
        s, e = P[c][2] / R, P[c][3] / R
        if e < t0 or s > t1: continue
        y = 1.2 + .28 * (n % 2); a.plot([max(s, t0), min(e, t1)], [y, y], color=(BLUE, ORANGE)[n % 2], lw=8, solid_capstyle="butt"); m = SEG[c]["start"] + SEG[c]["length"] / 2
        nx = P[A[n + 1]][2] / R if n < 35 else 1e9
        if e - nx > .055 and t0 < nx < t1: a.axvspan(nx, min(e, t1), ymin=.02, ymax=.72, color=INK, alpha=.4, lw=0)
        if t0 < m < t1: a.text(m, 1.72, c, ha="center", va="bottom", fontsize=30, color=(BLUE, ORANGE)[n % 2])
fig.savefig(O + "map.png", dpi=100); plt.close()
a7, a8 = P["7"], P["8"]; t = np.arange(len(X)) / R; fig, (a, b) = plt.subplots(2, 1, figsize=(10, 11.6), height_ratios=[1, 1.15], layout="constrained")
i, j = a8[2] + int(.03 * R), a8[2] + int(.13 * R); w = (t > 57.4) & (t < 61.4); a.plot(t[w], X[w] / abs(X[w]).max(), color=DIM, lw=.8); a.set_xlim(57.4, 61.4); a.set_ylim(-1.1, 2.9); a.set_yticks([])
for c in "78": a.text(SEG[c]["start"] + SEG[c]["length"] / 2, -1.08, c, ha="center", va="bottom", fontsize=32)
for p, y, col, c in ((a7, 1.3, BLUE, "7"), (a8, 2.1, ORANGE, "8")): a.plot([p[2] / R, p[3] / R], [y, y], color=col, lw=8, solid_capstyle="butt"); a.text(p[2] / R + .02, y + .14, f"The clip that says {c}", va="bottom")
a.axvspan(a8[2] / R, a7[3] / R, color=INK, alpha=.16, lw=0); a.plot([i / R, j / R], [-.75, -.75], color=INK, lw=6, solid_capstyle='butt'); a.set_xticks(range(58, 62), [f"{i} s" for i in range(58, 62)]); a.set_title("The recording, and two clips from it", loc="left", fontsize=27)
for y, u, col, lab in ((3.2, X[i:j], DIM, "The recording"), (1.6, a7[0][i - a7[1]:j - a7[1]], BLUE, "The end of the 7 clip"), (0, a8[0][i - a8[1]:j - a8[1]], ORANGE, "The start of the 8 clip")): b.plot(t[i:j], u / abs(u).max() * .5 + y, color=col, lw=1.8); b.text(t[i], y + .57, lab, va="bottom")
b.set_yticks([]); b.set_xticks([]); b.set_ylim(-.7, 4.4); b.set_xlim(t[i], t[j]); b.set_title("One tenth of a second of the gray strip, enlarged", loc="left", fontsize=27)
for q in (a, b): q.tick_params(length=0)
fig.savefig(O + "shared.png", dpi=100); plt.close()
y = snd(FULL, 44100)[:int(11.2 * 44100)]; f, s, Z = spectrogram(y, 44100, nperseg=2048, noverlap=1536); k = f < 14000
fig, a = plt.subplots(figsize=(10, 7.4), layout="constrained"); a.pcolormesh(s, f[k] / 1000, 10 * np.log10(Z[k] + 1e-14), cmap=LinearSegmentedColormap.from_list("b", [BG, "#1757ac", "#338ced", "#9dc8f7", "#ffffff"]), vmin=-112, vmax=-45, shading="nearest", rasterized=True)
a.set_yticks([0, 1.7, 4.8, 8, 12], ["0", "1,700 Hz", "4,800 Hz", "8,000 Hz", "12,000 Hz"]); a.set_xticks([SEG[c]["start"] + SEG[c]["length"] / 2 for c in "ABCDEF"], list("ABCDEF"), fontsize=32); a.tick_params(length=0)
fig.savefig(O + "gap.png", dpi=100); plt.close()
y = snd(FULL, 44100); L = "CGZ" + "TP" + "8H" + "2Q"; z = []
for n, c in enumerate(L): z += [y[int((SEG[c]["start"] - .12) * 44100):int((SEG[c]["start"] + SEG[c]["length"] + .12) * 44100)], np.zeros(int(44100 * (.9 if n in (2, 4, 6) else .25)))]
z = np.concatenate(z).astype(np.float32); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "-", "-b:a", "64k", O + "alike.mp3"], input=z.tobytes(), check=True); print("alike.mp3", len(z) / 44100, "s", L)
