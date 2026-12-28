"""python -B looks.py PACKEDFOLDER OUT.png: first look at RAPID, HOLDOUT and GOLDEN, WebM in use beside the packed MP4. One scale of loudness for each video. RAPID: in the WebM there is one channel, so left - right is empty."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from lib import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
P = Path(__file__).resolve().parents[2]; K = Path(sys.argv[1]) / "Second YouTube"; BG = "#0c0c0c"; cm = LinearSegmentedColormap.from_list("one", [BG, "#0d366b", "#2a78d6", "#86b6ef", "#eaf3fd"])
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": "#ffffff", "axes.labelcolor": "#c3c2b7", "xtick.color": "#c3c2b7", "ytick.color": "#c3c2b7", "axes.edgecolor": "#383835"})
use = lambda n: str(next(f for f in (P / "one-offs/second-channel").glob(f"*{n}*") if f.suffix == ".webm")); f, ax = plt.subplots(3, 2, figsize=(13, 9.6), facecolor=BG, constrained_layout=True)
for i, (n, t0, L, what, top) in enumerate((("RAPID", 0, 52, "left minus right", 20), ("HOLDOUT", 600, 10, "both sides together", 22), ("GOLDEN", 60, 10, "both sides together", 2))):
    for j, (c, p) in enumerate((("WebM in use", use(n)), ("MP4 in the 2023 archive", str(K / f"♐{n}.mp4")))):
        x = sound(p, t0, L, 2); x = x[:, 0] - x[:, 1] if n == "RAPID" else x.mean(1); F, T, Z = signal.stft(x, R, nperseg=2048 if n != "GOLDEN" else 8192); k = F <= top * 1000; a = ax[i, j]; a.set_facecolor(BG)
        im = a.pcolormesh(T + t0, F[k] / 1000, 20 * np.log10(abs(Z[k]) + 1e-12), cmap=cm, vmin=-110, vmax=-35, shading="auto", rasterized=True); a.set_title(f"{n}, {what}: {c}", loc="left", fontsize=11.5); a.set_xlim(t0, t0 + L); a.set_ylim(0, top)
        if j == 0: a.set_ylabel("Pitch (kHz)")
        if i == 2: a.set_xlabel("Seconds into the video")
cb = f.colorbar(im, ax=ax, shrink=.6, pad=.01); cb.set_label("Loudness (dB of full scale)"); cb.outline.set_edgecolor("#383835"); f.savefig(sys.argv[2], dpi=110, facecolor=BG)
