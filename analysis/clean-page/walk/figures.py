"""figures.py : the two drawings of this folder. python3 -B analysis/clean-page/walk/figures.py     (from the project folder)
right.png: three places of CLEAN 0's right channel. left.png: seven lines of the list from CLEAN 0's last stretch, and the 246 lines from analysis/clean-left/read2.txt"""
import glob, re, subprocess, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#e8e8e6", "#a0a0a5", "#5aa9e6", "#e7843a"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": DIM, "ytick.color": DIM, "axes.edgecolor": "#444", "font.size": 25, "axes.spines.top": False, "axes.spines.right": False})
f = glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*CLEAN 0-*")[0]
def side(c, a, n): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-af", "atrim=%f:%f,pan=mono|c0=c%d" % (a, a + n, c), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
x = side(1, 0, 20); F = np.fft.rfft(x); F[np.fft.rfftfreq(len(x), 1 / 44100) > 150] = 0; v = 128 + 128 * np.fft.irfft(F, len(x))
fig, ax = plt.subplots(3, 1, figsize=(10, 14), constrained_layout=True)
for a, first, text, new, title in ((ax[0], 2215 - 41, "...stabilitory...hold", (), "One round of the loop"), (ax[1], 4254 - 3, "hold......testing...stabil", (10, 17), '"testing", at 14.2 seconds'), (ax[2], 2215 - 3, "hold......testing...no_resultsst", (10, 17, 20, 30), '"no_results", at 7.4 seconds')):
    s = first * 147 + 129; t = np.arange(s - 73, s + 147 * len(text) - 60); a.plot((t - s) / 147, v[t], color=BLUE, lw=2.5); k = np.arange(len(text)); a.plot(k, v[s + 147 * k], "o", color=INK, ms=8)
    for i, c in enumerate(text): on = any(p <= i < q for p, q in zip(new[::2], new[1::2])); a.text(i, 137, c, ha="center", va="bottom", color=ORANGE if on else INK, fontsize=27, family="monospace", weight="bold" if on else "normal")
    a.set(ylim=(28, 158), xlim=(-1, len(text)), xticks=[], yticks=[46, 97, 122], yticklabels=[". 46", "a 97", "z 122"]); a.set_title(title, loc="left", fontsize=26); a.spines["bottom"].set_visible(False)
fig.savefig("analysis/clean-page/walk/right.png", dpi=100)
# left
w = {int(a): (float(b) / 1.0058, int(c)) for a, b, c in re.findall(r"(\d+):(-?[\d.]+)±[\d.]+/(\d+)", open("analysis/clean-left/read2.txt").read())}
w = {k: z for k, z in w.items() if k <= 31 or k >= 40}; print(len(w), "lines, largest miss %.2f" % max(abs(a - b) for a, b in w.values()))
y = 128 + side(0, 740, 9) * 128; best = max((np.corrcoef(y[s:s + 441 * 21:441], sum(([65 + i, 13, 10] for i in range(7)), []))[0, 1] - .02 * abs(y[s] - 65), s) for s in range(0, 768 * 441 - 9261, 5)); s = best[1]; print("place of the letter A:", s / 44100 + 740, best[0], y[s:s + 441 * 21:441].round(1).tolist())
fig, ax = plt.subplots(2, 1, figsize=(10, 13), constrained_layout=True); a = ax[0]; t = np.arange(s - 500, s + 441 * 21 - 100); a.plot((t - s) / 441, y[t], color=BLUE, lw=2.5)
for i in range(7): a.plot(3 * i, y[s + 1323 * i], "o", color=INK, ms=9); a.plot([3 * i + 1, 3 * i + 2], y[[s + 1323 * i + 441, s + 1323 * i + 882]], "o", color=DIM, ms=8); a.text(3 * i, 80, "%s\n%d" % (chr(65 + i), 65 + i), ha="center", va="bottom", fontsize=27, color=ORANGE)
a.set(ylim=(-5, 118), xticks=[], yticks=[10, 65], yticklabels=["10, 13", "65"]); a.set_title("Seven lines of the list", loc="left", fontsize=26); a.spines["bottom"].set_visible(False)
a = ax[1]; k = sorted(w); a.plot(k, [w[i][1] for i in k], "o", mfc="none", mec=ORANGE, ms=13, mew=2, label="predicted"); a.plot(k, [w[i][0] for i in k], ".", color=BLUE, ms=9, label="measured"); a.set(xlabel="Line of the list", ylabel="Byte", ylim=(0, 320), yticks=[0, 64, 128, 192, 255], xticks=[1, 64, 128, 192, 255]); a.legend(loc="upper left", frameon=False, ncol=2, handletextpad=.1); a.set_title("The 246 lines that follow the table", loc="left", fontsize=26)
fig.savefig("analysis/clean-page/walk/left.png", dpi=100)
