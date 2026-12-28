"""Lead's check of "DIAGONAL's list runs over one surface twice in the same order, about 2,613 triangles and then 12,087". Own reading of the video; imports nothing; the number 2,613 is not used.
A. SPLIT. Middles of the 14,700 triangles (mean colour of frames 3 k to 3 k + 2). For a split b (every 100 from 500 to 14,200) each triangle before b looks for its nearest triangle behind b (more than 60 places away). Score: rank correlation of the two places. The score alone favours nothing by itself: a list with one pass gives about 0 at any b. The best b must be found by a second measure, the share of places behind b that lie within 3% of (k / b) of the way, against the same with the part behind b turned round.
B. SIDES. For groups counted from frame 0, 1, 2: for each of the three sides the best partner anywhere in the list, in the opposite and in the same direction (sum of the distances of the two ends, in Y'UV with U and V weighted by a third). Share of sides whose opposite partner is nearer; 0.5 by chance.
Marks, fixed before running: best split within 2,400 to 2,850 with correlation over 0.8 and a share at least three times that of the reversed part; B over 0.65 from frame 0 and under 0.55 from frames 1 and 2."""
import glob, subprocess, numpy as np
from scipy.spatial import cKDTree
from scipy.stats import spearmanr
p = glob.glob("one-offs/second-channel/*DIAGONAL-*.webm")[0]
a = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-an", "-fps_mode", "passthrough", "-vf", "crop=24:24,format=yuv444p,scale=1:1:flags=area", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, 3).astype(float)
W = a * np.array([1, 1 / 3, 1 / 3]); n = 14700; X = W[:3 * n]; M = X.reshape(-1, 3, 3).mean(1); print(len(a), "frames"); r = []
for b in range(500, 14300, 100):
    t = cKDTree(M[b:]); d, j = t.query(M[:b], 1); k = np.arange(b); ok = b + j - k > 60; f = k[ok] / b; g = j[ok] / (n - b); r.append((round(float((np.abs(f - g) < .03).mean()), 3), b, round(float(spearmanr(f, g)[0]), 3), round(float((np.abs(1 - f - g) < .03).mean()), 3), int(ok.sum())))
r.sort(reverse=True); print("A. best splits (share within 3%, split, rank correlation, share with the second part reversed, triangles):", r[:6]); print("   splits at 1,500, 5,000, 7,300, 10,000:", [x for x in r if x[1] in (1500, 5000, 7300, 10000)])
b0 = r[0][1]; fine = []
for b in range(b0 - 150, b0 + 151, 5):
    t = cKDTree(M[b:]); j = t.query(M[:b], 1)[1]; fine.append((round(float((np.abs(np.arange(b) / b - j / (n - b)) < .02).mean()), 4), b))
print("   finer (share within 2%):", sorted(fine, reverse=True)[:6])
for s in (0, 1, 2):
    x = W[s: s + 3 * (n - 1)].reshape(-1, 3, 3); m = len(x); P = np.concatenate([np.concatenate([x[:, i], x[:, (i + 1) % 3]], 1) for i in range(3)]); Q = np.concatenate([P[:, 3:], P[:, :3]], 1); T = cKDTree(P); own = np.tile(np.arange(m), 3)
    def near(z):
        d, j = T.query(z, 6); bad = own[j] == own[:, None]; d = np.where(bad, 9e9, d); return d.min(1)
    o, e = near(Q), near(P); l = np.linalg.norm(P[:, :3] - P[:, 3:], axis=1) > 4; print(f"B. from frame {s}: opposite partner nearer for {(o < e)[l].mean():.3f} of {int(l.sum())} sides over 4 levels long (equal: {(o == e)[l].mean():.3f})")
