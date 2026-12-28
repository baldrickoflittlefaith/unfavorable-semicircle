"""python -B figure.py BRINEFOLDER OUT.png: right - left/g of BRINE 2, 7 and 8 from both copies (the files brine.py writes), as spectrograms on one scale of loudness. Nothing else is done to the sound."""
import sys
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy.signal import stft
D, out = sys.argv[1:3]; R = 44100; BG, INK, MUT = "#0c0c0c", "#ffffff", "#c3c2b7"
cm = LinearSegmentedColormap.from_list("one", [BG, "#0d366b", "#2a78d6", "#86b6ef", "#eaf3fd"])
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": MUT, "xtick.color": MUT, "ytick.color": MUT, "axes.edgecolor": "#383835"})
f, ax = plt.subplots(3, 2, figsize=(13, 9.6), facecolor=BG, constrained_layout=True)
for i, (n, t0) in enumerate(((2, 100), (7, 79), (8, 95))):
    for j, (c, name) in enumerate((("WebM", "WebM, the copy in use"), ("MP4", "MP4, the copy in the 2023 archive"))):
        x = np.fromfile(f"{D}/brine{n}-{c}.f32", "<f4")[t0 * R:(t0 + 15) * R]; F, T, Z = stft(x, R, nperseg=4096, noverlap=3072); k = F < 3000
        a = ax[i, j]; a.set_facecolor(BG); im = a.pcolormesh(T + t0, F[k] / 1000, 20 * np.log10(abs(Z[k]) + 1e-12), cmap=cm, vmin=-110, vmax=-45, shading="auto", rasterized=True)
        a.set_title(f"BRINE {n}: {name}", loc="left", fontsize=11.5, color=INK); a.set_xlim(t0, t0 + 15)
        if j == 0: a.set_ylabel("Pitch (kHz)")
        if i == 2: a.set_xlabel("Seconds into the video")
cb = f.colorbar(im, ax=ax, shrink=.6, pad=.01); cb.set_label("Loudness (dB of full scale)"); cb.outline.set_edgecolor("#383835")
f.savefig(out, dpi=120, facecolor=BG)
