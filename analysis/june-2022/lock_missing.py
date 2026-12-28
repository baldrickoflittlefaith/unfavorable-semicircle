"""Did whoever posted LOCK in June 2022 have the original?  LOCK's video keeps only about 30 of every 38 pixels.
Match each video frame to a pixel of the posted 250x250 picture, then look at the pixels no video frame shows."""
import numpy as np
from PIL import Image
P = np.asarray(Image.open("sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).reshape(-1, 3).astype(float)
V = np.fromfile("viewer/composites/one-offs/lock.rgb", np.uint8).reshape(-1, 3).astype(float)
n = len(V); print("posted pixels", len(P), "video frames", n)
cor = lambda a, b: np.corrcoef(a.ravel(), b.ravel())[0, 1]
best = []
for r in ("floor", "round", "ceil"):
    for off in np.arange(-3, 3.01, .05):
        i = getattr(np, r)(np.arange(n) * 38 / 30 + off).astype(int); ok = (i >= 0) & (i < len(P))
        best.append((cor(V[ok], P[i[ok]]), r, off))
print("best alignments", [(round(c, 4), r, o) for c, r, o in sorted(best, reverse=True)[:4]])
c, r, off = max(best)
i = getattr(np, r)(np.arange(n) * 38 / 30 + off).astype(int); i = i[(i >= 0) & (i < len(P))]
shown = np.zeros(len(P), bool); shown[i] = True; gone = ~shown
print("pixels no frame shows", gone.sum(), f"{gone.mean():.1%}")
g = P.sum(1) / 3; I = g.reshape(250, 250); G = gone.reshape(250, 250)
print("mean brightness shown / missing", g[shown].mean().round(2), g[gone].mean().round(2), " share lit", (g[shown] > 40).mean().round(3), (g[gone] > 40).mean().round(3))
# If the gaps had been filled from the video, a missing pixel would copy the pixel before or after it in the row.
j = np.flatnonzero(gone); j = j[(j > 0) & (j < len(P) - 1)]; k = np.flatnonzero(shown); k = k[(k > 0) & (k < len(P) - 1)]
near = lambda q: np.minimum(abs(P[q] - P[q - 1]).max(1), abs(P[q] - P[q + 1]).max(1))
mid = lambda q: abs(P[q] - (P[q - 1] + P[q + 1]) / 2).max(1)
for name, q in (("missing", j), ("shown", k)):
    L = q[g[q] > 40]
    print(f"{name}: lit pixels {len(L)}; equal (within 8) to a neighbour {(near(L) <= 8).mean():.3f}; equal to the average of both {(mid(L) <= 8).mean():.3f}; median difference {np.median(near(L)):.0f}")

print("\nOther explanations")
R = np.fromfile("viewer/composites/one-offs/relock.rgb", np.uint8).reshape(-1, 3).astype(float)
print("RELOCK frames", len(R), "correlation with LOCK, frame by frame", round(cor(R, V), 4))
m = np.zeros((250, 250), bool); c = []
for off in np.arange(-1, 1.01, .05):   # does any alignment of RELOCK cover the missing pixels?
    q = np.floor(np.arange(len(R)) * 38 / 30 + off).astype(int); ok = (q >= 0) & (q < len(P)); c.append((round(cor(R[ok], P[q[ok]]), 4), off, int(np.isin(np.flatnonzero(gone), q[ok]).sum())))
print("RELOCK best fit (correlation, offset, missing pixels covered)", max(c))
# Does the unseen detail belong to the picture?  Compare each pixel with a blur of the VIDEO's pixels around it (never the posted ones).
Y = np.zeros(len(P)); Y[i] = V[:len(i)].sum(1) / 3; W = shown.astype(float)
def around(a, r=2):
    A = a.reshape(250, 250); s = np.zeros((250, 250))
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx or dy: s += np.roll(A, (dy, dx), (0, 1))
    return s.ravel()
E_ = around(Y * W) / np.maximum(around(W), 1)
print("fit to the video's surroundings: shown", round(cor(g[shown], E_[shown]), 3), " missing", round(cor(g[gone], E_[gone]), 3))
rng = np.random.default_rng(1); s = [cor(rng.permutation(g[gone]), E_[gone]) for _ in range(1000)]
print("same, missing pixels shuffled: highest of 1000", round(max(s), 3))
w = lambda q: (P[q].max(1) - P[q].min(1))
print("colourfulness of lit pixels: shown", w(k[g[k] > 40]).mean().round(1), "missing", w(j[g[j] > 40]).mean().round(1))
