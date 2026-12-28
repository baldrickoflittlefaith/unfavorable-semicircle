"""T1c: the dots of lost BRILL videos in BRILL 49999, against MWire's picture. nice PYTHON -B analysis/reddit-reading/lost_dots.py > analysis/reddit-reading/lost_dots.txt
Writes lost-dots-of-49999.npz: number, x, y, level (above the frame's median, grey) for every dot of 10 levels or more of the lost numbers 29274 to 40220."""
import csv, glob, subprocess, numpy as np
from PIL import Image
from scipy.ndimage import maximum_filter
f = glob.glob("one-offs/second-channel/*BRILL 49999-D9X9*.webm")[0]
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, 50, 50).astype(np.float32); d = v - np.median(v, axis=(1, 2), keepdims=True); num = np.array([int(38 * k / 30 + .35) for k in range(len(v))])
def top(a, b): return d[(num >= a) & (num <= b)].max(0)
R = list(csv.DictReader(open("analysis/brill-lost-dots/lost-dots.csv"))); print("columns", list(R[0]), len(R), "places")
M = np.zeros((50, 50)); kx, ky = [k for k in R[0] if k.lower() in ("x", "column", "col")][0], [k for k in R[0] if k.lower() in ("y", "row")][0]
for r in R: M[int(r[ky]), int(r[kx])] = 1
like = lambda a, b: np.corrcoef(a.ravel(), b.ravel())[0, 1]
own = top(31089, 32084); o = [like(top(a, a + 995), M) for a in range(0, 49000, 1000) if not 30093 <= a <= 32084][::1]
o = o[:30] if len(o) < 30 else [o[i] for i in np.linspace(0, len(o) - 1, 30).astype(int)]
turn = [np.rot90(own[:, ::s], k) for s in (1, -1) for k in range(4)][1:]; t = [like(x, M) for x in turn]
print(f"{((num >= 31089) & (num <= 32084)).sum()} of 996 numbers are shown; likeness with MWire's places {like(own, M):.3f}; 30 other blocks highest {max(o):.3f}; mirrored or turned highest {max(t):.3f}")
s = np.sort(own.ravel())[::-1]; print("of the strongest places in the long video, share that MWire's picture shows:", [(n, round(float(M[own >= s[n - 1]].mean()), 2)) for n in (100, 300, 600, 1000)], "; share of all places it shows", M.mean().round(3))
# exact order: where in the lost range does MWire's picture fit best?
sh = [(like(top(a, a + 995), M), a) for a in range(29300, 34000, 50)]; print("best start of a block of 996, steps of 50:", [(a, round(float(c), 3)) for c, a in sorted(sh, reverse=True)[:5]])
p = np.abs(d); pk = (p >= 10) & (p == maximum_filter(p, size=(1, 3, 3))); pk[(num < 29274) | (num > 40220)] = False; k, y, x = np.nonzero(pk)
np.savez_compressed("analysis/reddit-reading/lost-dots-of-49999.npz", number=num[k].astype(np.uint16), x=x.astype(np.uint8), y=y.astype(np.uint8), level=d[k, y, x].astype(np.int16))
print(len(k), "dots of 10 levels or more in", len(set(num[k].tolist())), "lost videos, of", len(set(num[(num >= 29274) & (num <= 40220)].tolist())), "shown and", 40220 - 29274 + 1, "lost;", round(len(k) / len(set(num[k].tolist())), 1), "for each")
for a, b in ((0, 29273), (29274, 40220), (40221, 49998)): q = (num >= a) & (num <= b); w = (p[q] >= 30) & (p[q] == maximum_filter(p[q], size=(1, 3, 3))); print(f"numbers {a} to {b}: {q.sum()} frames, dots of 30 levels or more for each frame {w.sum() / q.sum():.1f}, frames without any {(w.sum((1, 2)) == 0).mean():.3f}")
