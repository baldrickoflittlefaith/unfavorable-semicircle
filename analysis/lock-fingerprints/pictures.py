"""The ten pictures of 2 September 2026: are the portions alike because they are the same data? Check E of CHECKS.txt.
  nice PYTHON_WITH_MATPLOTLIB -I -B pictures.py FOLDER_OF_THE_ARCHIVE FOLDER_OF_THE_PICTURES OUT.png > pictures.txt"""
import re, sys, numpy as np
from PIL import Image
arc, pics, out = sys.argv[1:]; EXT = {"PE": "pe", "JPG": "jpg", "GZIP": "gz", "BZIP": "bz", "ICO": "ico", "TXTa": "txt"}; place, name = {}, ""
for line in open(arc + "/LOCK.log"):
    if m := re.match(r"Searching: (\w+)", line): name = m[1]; k = 0
    if m := re.match(r"\d+/\d+ @ ([\d,]+)", line): k += 1; place[f"LOCK.{k}.{EXT[name]}"] = int(m[1].replace(",", ""))
TEN = ["LOCK.1.jpg", "LOCK.1.pe"] + [f"LOCK.{i}.{e}" for e in ("bz", "gz") for i in (1, 2, 3, 4)]
def disorder(b, size=1024):                # how evenly the 256 values are spread in each 1,024 bytes; 1 is fully even
    r = []
    for i in range(0, len(b), size): c = np.bincount(b[i:i + size], minlength=256); p = c[c > 0] / c.sum(); r.append(-(p * np.log2(p)).sum() / 8)
    return np.array(r)
def drawn(f):                              # heights of the yellow line, read from the picture; axes box found from the black area
    a = np.asarray(Image.open(f).convert("RGB")).astype(int); black = a.sum(2) < 30; cols = np.flatnonzero(black.sum(0) > 100); rows = np.flatnonzero(black.sum(1) > 100)
    y = (a[:, :, 0] > 120) & (a[:, :, 1] > 120) & (a[:, :, 2] < 90); x = np.flatnonzero(y.any(0)); return x, np.array([np.flatnonzero(y[:, c]).mean() for c in x]), cols[[0, -1]], rows[[0, -1]]
data = {t: np.fromfile(f"{arc}/{t}", "u1") for t in TEN}; full = np.unpackbits(np.fromfile(arc + "/LOCK.1.gz", "u1")); first = place["LOCK.1.gz"]
print("1. Were the pictures drawn from the files of 2024? Likeness of the drawn line to the evenness of each 1,024 bytes of the file of the same name, and the best for another of the ten files")
def fit(t, u):
    x, y, c, r = L[t]; e = disorder(data[u]); g = np.linspace(x[0] + 2, x[-1] - 2, len(e)); return -np.corrcoef(np.interp(x, g, e), y)[0, 1]
L = {t: drawn(f"{pics}/2026-{t}.png") for t in TEN}
for t in TEN: o = max((fit(t, u), u) for u in TEN if u != t); print(f"  {t:11s} own {fit(t, t):.3f}, best other {o[0]:.3f} ({o[1]})")
print("2. Every portion against the longest, bit by bit, at the difference of the places")
for t in TEN: b = np.unpackbits(data[t]); q = full[place[t] - first:]; n = min(len(b), len(q)); print(f"  {t:11s} begins at bit {place[t]:>7,}, ends at the end of LOCK; equal bits {(b[:n] == q[:n]).mean():.6f} of {n:,}; share of the portion that all ten hold {(790000 - max(place[u] for u in TEN)) / n:.2f}")
print("3. Control: ten portions that begin at random bits, without any mark. Mean likeness of the curves, each stretched to the full width as in the pictures")
def alike(P): G = [np.interp(np.linspace(0, 1, 200), np.linspace(0, 1, len(e)), e) for e in P]; c = np.corrcoef(G); return c[np.triu_indices(len(G), 1)].mean()
def portion(p): b = full[p - first:]; return disorder(np.packbits(b[:len(b) // 8 * 8]))
rng = np.random.default_rng(3); R = [alike([portion(int(p)) for p in rng.integers(first, max(place[u] for u in TEN), 10)]) for _ in range(50)]
print(f"  tukkek's ten {alike([disorder(data[t]) for t in TEN]):.3f}; 50 sets of ten random portions from the same range: mean {np.mean(R):.3f}, {min(R):.3f} to {max(R):.3f}")
print("  Starts of portions compared alone: the first 1,024 bytes (8,192 bits) of the ten, share of equal bits between different portions")
B = [np.unpackbits(data[t])[32:8192] for t in TEN]; q = [(a == b).mean() for i, a in enumerate(B) for b in B[:i]]; r = [full[int(p):int(p) + 8160] for p in rng.integers(0, len(full) - 9000, 40)]; q2 = [(a == b).mean() for i, a in enumerate(r) for b in r[:i]]
print(f"  tukkek's ten: mean {np.mean(q):.3f} ({min(q):.3f} to {max(q):.3f}); random starts in LOCK: mean {np.mean(q2):.3f} ({min(q2):.3f} to {max(q2):.3f})")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 12, "text.color": "#ddd", "axes.labelcolor": "#ddd", "xtick.color": "#bbb", "ytick.color": "#bbb", "axes.edgecolor": "#555"})
f, ax = plt.subplots(2, 1, figsize=(9, 8), facecolor="#0c0c0c", layout="constrained"); C = plt.cm.viridis(np.linspace(.25, 1, 10)); order = sorted(TEN, key=place.get)
for i, t in enumerate(order):
    e = disorder(data[t]); ax[0].plot(np.linspace(0, 1, len(e)), e + .35 * (9 - i), color=C[i], lw=1.3); ax[0].text(1.01, .72 + .35 * (9 - i), t, color=C[i], fontsize=10, va="center")
    ax[1].plot((place[t] + np.arange(len(e)) * 8192 + 4096) / 480 / 60, e, color=C[i], lw=1.2); ax[1].plot([place[t] / 28800], [.12], "^", color=C[i], ms=7)
ax[0].set(title="As posted: each portion stretched to the full width", yticks=[], xlabel="from the mark to the end of the portion", xticks=[], xlim=(0, 1.13)); ax[1].set(title="At their places in LOCK: one curve. Triangles: where each portion begins", xlabel="minute of LOCK", ylabel="evenness of the bytes", ylim=(.08, 1))
for a in ax: a.set_facecolor("#0c0c0c")
f.savefig(out, dpi=90, facecolor="#0c0c0c")
