"""The two pictures.   PY figures.py PCM"""
from common import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
D = 5.578579; a, b = sound("b9", 2, 1), sound("b3", 2, 1); x = np.r_[a, b]; n = len(x) // 441; lv = 20 * np.log10(np.sqrt((x[:n * 441].reshape(-1, 441) ** 2).mean(1)) + 1e-6)
s = 364.3675 + 2.4671 - 2 - np.floor((364.3675 + .4671) / D) * D; m = int((n / 100 - s) / D); I = np.array([np.interp(s + (k + np.arange(558) / 558) * D, np.arange(n) / 100, lv) for k in range(m)])
f, ax = plt.subplots(figsize=(10, 8)); ax.imshow(I, aspect="auto", extent=(0, D, m, 0), cmap="gray", vmin=np.percentile(I, 1), vmax=np.percentile(I, 99.7), interpolation="nearest"); j = (364.3675 - s) / D; ax.axhline(j, color="orange", lw=1.5); ax.text(5.5, j - 1.2, "BROTHER 9", color="orange", ha="right", fontsize=13, weight="bold"); ax.text(5.5, j + 3.2, "BROTHER 3", color="orange", ha="right", fontsize=13, weight="bold"); ax.set_xlabel("seconds in the line"); ax.set_ylabel(f"line, {D:.4f} s each"); f.tight_layout(); f.savefig(H + "/brother-9-then-3.png", dpi=90)
P0, B = .71512, .78331644; X = [sound("brill", 2, c) for c in (0, 1)]; f, ax = plt.subplots(2, 4, figsize=(14, 5.5), sharex=True)
for i, k in enumerate((255, 357, 515, 1075)):
    t = int(round((P0 + k * B) * R))
    for c in (0, 1): ax[c][i].plot(np.arange(-330, 330) / 44.1, X[c][t - 330:t + 330], lw=1, color="#1f5fa8"); ax[c][i].axvline(0, color="orange", lw=1, zorder=0); ax[c][i].set_title(f"{('left', 'right')[c]}, place {k}, {P0 + k * B:.3f} s", fontsize=10)
    ax[1][i].set_xlabel("milliseconds")
f.tight_layout(); f.savefig(H + "/brill-joins.png", dpi=90)
