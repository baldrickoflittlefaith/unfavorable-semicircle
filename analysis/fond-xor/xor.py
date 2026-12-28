"""FOND, all eight videos combined with XOR: where do the 7- and 8-pixel strips come from, and is anything left without them?
python3 -I analysis/fond-xor/xor.py      Input: viewer/composites/series/fond-0..7.rgb (one average colour per saved frame)"""
from pathlib import Path
import numpy as np
from PIL import Image
OUT = Path("analysis/fond-xor"); V = [np.fromfile(f"viewer/composites/series/fond-{i}.rgb", np.uint8).reshape(-1, 3) for i in range(8)]
n = len(V[0]); xor = lambda vs: np.bitwise_xor.reduce(np.stack(vs))
def runs(a):
    e = np.flatnonzero(np.abs(np.diff(a.astype(int), axis=0)).max(1) > 4) + 1; v, c = np.unique(np.diff(e), return_counts=True); return {int(a): int(b) for a, b in zip(v, c) if b > 20}
print("saved frames", n, "| strips in one video", runs(V[0]), "| in the XOR", runs(xor(V)))
# picture k is shown from second k/4, that is from saved frame 7.5k; take the frame in the middle of each
k = np.arange(int(n / 7.5)); mid = (np.ceil(k * 7.5) + 3).astype(int); T = [v[mid[mid < n]] for v in V]; m = len(T[0]); X = xor(T)
print("true pictures per video", m, "| last picture that isn't black", [int(np.flatnonzero(t.max(1) > 12).max()) for t in T])
rng = np.random.default_rng(1); m2 = min(int(np.flatnonzero(t.max(1) > 12).max()) for t in T) + 1; T = [t[:m2] for t in T]; X = xor(T); print("using the first", m2)
def order(a, w): a = a.astype(float); return float(np.mean([np.corrcoef(a[:-w, c], a[w:, c])[0, 1] for c in range(3)]))
W = range(1, 401)
def report(name, a):
    q = np.array([order(a, w) for w in W]); o = np.argsort(-np.abs(q))[:4]; print(f"{name}: strongest likeness at any spacing 1-400:", [(int(W[i]), round(float(q[i]), 3)) for i in o]); return np.abs(q).max()
report("FOND 0 alone", T[0]); r = report("XOR of all eight", X)
sh = [np.abs([order(xor([np.roll(t, int(s), 0) for t, s in zip(T, rng.integers(400, m2 - 400, 8))]), w) for w in W]).max() for _ in range(100)]
print("same, with the videos slid against each other, 100 tries: median", round(float(np.median(sh)), 3), "highest", round(max(sh), 3), "| as high as the real one:", int(np.sum(np.array(sh) >= r)))
print("share of bits set, by bit from high to low", [round(float((X >> b & 1).mean()), 3) for b in range(7, -1, -1)])
b = X.tobytes(); print("starts with", b[:24].hex(), "| printable bytes", round(np.mean([32 <= c < 127 for c in b]), 3), "(random: 0.371)")
for i in (0, 4): print("likeness between videos", i, [round(float(np.corrcoef(T[i].ravel(), T[j].ravel())[0, 1]), 2) for j in range(8)])
def im(a, w, s): h = len(a) // w; return Image.fromarray(a[:h * w].reshape(h, w, 3)).resize((w * s, h * s), 0)
A = im(xor(V), 200, 3); B = im(X, 100, 6); S = Image.new("RGB", (1220, 660), "#444"); S.paste(A, (0, 0)); S.paste(B, (620, 0)); S.save(OUT / "xor-before-after.png")
