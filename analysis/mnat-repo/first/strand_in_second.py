"""STRAND 100 to 198 as the first 60 s of the SECOND clips with the same numbers: each clip put at 1,800 pixels a clip (72 s at 25 a second), its last 300 pixels left open.
If that is right, one row length must line the clips up although each is cut short.  Rival: STRAND is a picture of its own; then its own spacing of 1,500 a clip does at least as well.
Part 2: each clip searched in extra's picture of SECOND.    python3 -I strand_in_second.py PROJECT"""
import sys, numpy as np
from PIL import Image
P = sys.argv[1] + "/"; Image.MAX_IMAGE_PIXELS = None
s = np.asarray(Image.open(P + "analysis/twitter-pages/strand-599-repeats-out.png").convert("RGB")).astype(float).reshape(-1, 3)[:199 * 1500 if 199 * 1500 <= 599 * 499 else None]
s = np.concatenate([s, np.full((199 * 1500 - len(s), 3), np.nan)]) if len(s) < 199 * 1500 else s; c = s.reshape(199, 1500, 3); print("clips", c.shape, "; empty clips", [k for k in range(199) if np.nanmax(c[k]) < 8])
def like(a, b):
    m = ~(np.isnan(a[:, 0]) | np.isnan(b[:, 0])); a = a[m] - a[m].mean(0); b = b[m] - b[m].mean(0); return float((a * b).sum() / ((a * a).sum() * (b * b).sum()) ** .5)
def best(first, last, step, lo, hi):
    x = np.full(((last - first + 1) * step, 3), np.nan)
    for k in range(first, last + 1): x[(k - first) * step:(k - first) * step + 1500] = c[k]
    r = {w: like(x[w:], x[:-w]) for w in range(lo, hi)}; o = sorted(r, key=r.get)[::-1]; return [(w, round(r[w], 3)) for w in o[:4]], "middle of all", round(float(np.median(list(r.values()))), 3)
print("clips 100 to 116, 1,800 a clip:", best(100, 116, 1800, 500, 4500)); print("clips 118 to 198, 1,800 a clip:", best(118, 198, 1800, 500, 4500)); print("   as posted, 1,500 a clip:", best(118, 198, 1500, 500, 4500)); print("clips 0 to 62, 1,800 a clip:", best(0, 62, 1800, 500, 4500), "\\n   1,500 a clip:", best(0, 62, 1500, 500, 4500))
# part 2: repeats put back (every fifth pixel twice), looked for in the picture as it is
f = np.asarray(Image.open(P + "sources/community-wiki/docs/SECOND.composite.reduced.full.jpg").convert("L")).astype(float).ravel()[:3598 * 200]
def slide(q, x):
    n = 1 << 20; q = q - q.mean(); r = np.fft.irfft(np.fft.rfft(x, n) * np.conj(np.fft.rfft(q, n)), n)[:len(x) - len(q) + 1]; a = np.cumsum(np.r_[0, x]); b = np.cumsum(np.r_[0, x * x]); m = len(q); v = b[m:] - b[:-m] - (a[m:] - a[:-m]) ** 2 / m; return r / np.sqrt(np.maximum(v, 1) * (q @ q))
g = c @ [.299, .587, .114]; hit = []
for k in range(199):
    if k == 63: continue
    q = np.repeat(g[k], [2 if j % 5 == 3 else 1 for j in range(1500)]); r = slide(q, f); j = int(r.argmax()); rb = slide(q[::-1], f).max(); hit.append((k, j, r[j], rb))
h = np.array(hit)
for a, b in ((0, 99), (100, 198)):
    z = h[(h[:, 0] >= a) & (h[:, 0] <= b)]; print(f"STRAND {a} to {b}: likeness with the best place {np.median(z[:, 2]):.2f} (lowest tenth {np.percentile(z[:, 2], 10):.2f}); read backwards {np.median(z[:, 3]):.2f}, highest {z[:, 3].max():.2f}")
z = h[h[:, 0] >= 100]; sk = np.array([sum(q < k for q in (38, 48, 117)) for k in z[:, 0]]); e = z[:, 1] / 2159.4 - (z[:, 0] - sk); print("number of the place minus number of the clip (skips 38, 48, 117 taken off): within 0.1 in", int((abs(e) < .1).sum()), "of", len(z)); print("   the others:", [(int(a), round(float(b), 2), round(float(x), 2)) for a, b, x in zip(z[:, 0], z[:, 2], e) if abs(x) >= .1]); k = abs(e) < .1; p = np.polyfit(z[k, 0] - sk[k], z[k, 1], 1); print("   pixels a clip in extra's picture: %.2f" % p[0], "; start of clip 0 at %.0f" % p[1])
