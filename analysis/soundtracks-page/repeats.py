"""Draws repeats.png: where the first 11 minutes 55 seconds of PORT are heard again in its soundtrack, measured from the saved copy. Run from the project folder:
  nice python3 -B analysis/soundtracks-page/repeats.py > analysis/soundtracks-page/repeats.txt
Pieces of 8 seconds, one every 12 seconds, are laid over the whole left channel at 4,000 samples a second. A place counts where the likeness is 0.8 or more. The same pieces played backwards give the comparison."""
import glob, subprocess, sys; sys.path.insert(0, "analysis/diagrams-sound")
import numpy as np
from look import *
R, P, L = 4000, 8, 715.354; f = sorted(glob.glob("archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/*PORT*"))[0]
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-af", f"pan=mono|c0=c0,aresample={R}", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, np.float32).astype(np.float32)
import scipy.fft as F; n = P * R; N = F.next_fast_len(len(x) + n, real=True); X = F.rfft(x, N); e = np.concatenate([[0], np.cumsum(x.astype(float) ** 2)]); e = np.sqrt(np.maximum(e[n:] - e[:-n], 1e-6)); hits = []; back = []
for t in np.arange(0, L - P, 12):
    u = x[int(t * R):int(t * R) + n]
    for v, keep in ((u, True), (u[::-1], False)):
        q = F.irfft(X * np.conj(F.rfft(v, N)), N)[:len(x) - n + 1] / (e * np.sqrt((v.astype(float) ** 2).sum()))
        if not keep: back.append(float(q.max())); continue
        while q.max() >= .8: j = int(q.argmax()); hits.append((float(t), j / R, float(q[j]))); q[max(0, j - n):j + n] = 0
H = np.array(hits); later = H[H[:, 1] - H[:, 0] > 1]; line = np.round((later[:, 1] - later[:, 0]), 2); v, c = np.unique(line, return_counts=True)
print("pieces:", len(np.arange(0, L - P, 12)), " places found later in the video:", len(later), " highest likeness backwards:", round(max(back), 2)); print("distance in seconds: pieces, for distances with 5 or more:", ", ".join(f"{a:.2f}: {b}" for a, b in zip(v, c) if b >= 5)); print("median likeness of the later places:", round(float(np.median(later[:, 2])), 3))
plt.rcParams.update({"font.size": 25, "font.family": ["Noto Sans", "DejaVu Sans"], "axes.labelcolor": INK}); fig, a = plt.subplots(figsize=(10, 6), layout="constrained")
first = H[H[:, 1] - H[:, 0] <= 1]; a.plot(first[:, 1] / 60, first[:, 0] / 60, "o", ms=7, color="#a5a49e", mec="none"); a.plot(later[:, 1] / 60, later[:, 0] / 60, "o", ms=7, color=BLUE, mec="none")
a.text(1, 13.1, "first playing", color="#c5c4be", fontsize=23); a.text(23, 13.1, "the same sound again", color=BLUE, fontsize=23); a.set_xlim(0, len(x) / R / 60); a.set_ylim(0, 14.4); a.set_yticks([0, 4, 8, 12]); a.set_xticks(range(0, 71, 10)); a.set_xlabel("minutes into the video"); a.set_ylabel("minutes into\nthe passage"); a.grid(color="#2f2f2d", lw=1); a.set_axisbelow(True); a.tick_params(length=0); [s.set_visible(False) for s in a.spines.values()]
fig.savefig("analysis/soundtracks-page/repeats.png", dpi=100)
