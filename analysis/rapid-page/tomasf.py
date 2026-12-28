"""Tomas F's two composites against the frames of the video. Run from the project folder: nice python3 -B analysis/rapid-page/tomasf.py > analysis/rapid-page/tomasf.txt"""
import numpy as np
from PIL import Image
g = np.fromfile("viewer/composites/one-offs/rapid.rgb", np.uint8).reshape(-1, 3).max(1).astype(int)
for n in ("RAPID_composite.png", "RAPID_composite_497.png"):
    a = np.array(Image.open("sources/community-wiki/docs/" + n).convert("RGB")).max(2).astype(int); h, w = a.shape; b = a.ravel()
    for s in (0, 1, 2):
        m = min(len(b), len(g) - s); d = np.abs(b[:m] - g[s:s + m]); print(f"{n} {w} x {h}: from frame {s}, {m} pixels, within 12 levels of 255: {(d <= 12).mean():.4f}, largest difference {d.max()}")
print("\nWhere pieces of 400 pixels of the 498 and 497 composites lie in the video: picture row and column of the piece's start, best frame, likeness (1 the same)")
def find(b, st, L=400):
    k = b[st:st + L] - b[st:st + L].mean(); lo, hi = max(0, int(st * 1.0) - 3000), min(len(g), st + 5000 + L); w = g[lo:hi].astype(float); c = np.cumsum(np.r_[0, w]); q = np.cumsum(np.r_[0, w * w]); n = len(w) - L + 1
    m = (c[L:] - c[:-L]) / L; v = np.sqrt(np.maximum(q[L:] - q[:-L] - L * m * m, 1e-6)); r = np.correlate(w, k, "valid") / v / np.sqrt((k * k).sum() + 1e-6); i = int(r.argmax()); return lo + i, r[i]
for n in ("RAPID_composite.png", "RAPID_composite_497.png"):
    b = np.array(Image.open("sources/community-wiki/docs/" + n).convert("RGB")).max(2).astype(float); w = b.shape[1]; b = b.ravel(); o = []
    for st in range(0, len(b) - 400, 9973):
        i, r = find(b, st); o.append((st, i, r))
    print(n); print("   " + "; ".join(f"{s}->{i} ({i - s:+d}, {r:.2f})" for s, i, r in o)); u = [(s, i) for s, i, r in o if r > .8]
    t = np.median([(i2 - i1) / (s2 - s1) for x, (s1, i1) in enumerate(u) for s2, i2 in u[x + 1:]]); print(f"   {len(u)} of {len(o)} pieces over 0.8: frames per pixel, middle of all pairs {t:.6f} (250/249 = {250 / 249:.6f}); a row of {w} covers {t * w:.2f} frames")
print("\nThe composite of 498 rebuilt from the video with one frame in every P left out, first gap after frame F: share of pixels within 12 levels")
b = np.array(Image.open("sources/community-wiki/docs/RAPID_composite.png").convert("RGB")).max(2).astype(int).ravel(); res = []
for P in range(246, 255):
    for F in range(P):
        k = np.arange(len(g)); y = g[k % P != F][:len(b)]; m = min(len(y), len(b)); res.append(((np.abs(y[:m:7] - b[:m:7]) <= 12).mean(), P, F))
res.sort(reverse=True); a, P, F = res[0]; y = g[np.arange(len(g)) % P != F][:len(b)]; m = min(len(y), len(b))
print(f"   best: 1 in {P}, frame {F} of each: {(np.abs(y[:m] - b[:m]) <= 12).mean():.4f} of {m} pixels; best with another P: {max(r for r in res if r[1] != P)[0]:.4f}; middle of all {np.median([r[0] for r in res]):.4f}")
