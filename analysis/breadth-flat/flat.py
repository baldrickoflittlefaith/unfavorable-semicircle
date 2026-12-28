"""flat.py BREADTH0.npy BREADTH1.npy : the list of BREADTH as a flat picture, 1,376 x 1,299. Input: the mean colour of each frame (788,571 x 3 for each video).
Frame n holds entry (102 n + 414) // 90 of its video's list; places in the common list as in analysis/breadth-hidden/sheet.py. The 12 of 102 entries that no frame shows copy the entry before them.
Writes breadth-flat.png (every entry one pixel), breadth-flat-stretched.png (same, contrast raised around the middle colour) and prints the counts and the likeness from row to row at several widths."""
import sys, numpy as np
from PIL import Image
D = "analysis/breadth-flat/"; W, H = 1376, 1299; N = W*H; G = np.zeros((N, 3)); K = np.zeros(N, int)
for f, off in ((sys.argv[1], -6), (sys.argv[2], 9310*96-54)):
    a = np.load(f); e = (102*np.arange(len(a))+414)//90+off; k = (e >= 0) & (e < N); np.add.at(G, e[k], a[k]); np.add.at(K, e[k], 1)
has = K > 0; G[has] /= K[has][:, None]; last = np.maximum.accumulate(np.where(has, np.arange(N), 0)); F = G[last]
print("places", N, "=", W, "x", H, "| shown by a frame", has.sum(), f"= {has.mean():.1%} | filled from the entry before", (~has).sum())
hue = lambda c: np.arctan2(3**.5*(c[:, 1]-c[:, 2]), 2*c[:, 0]-c[:, 1]-c[:, 2])
for name, a, b in (("rows 1 to 213", 0, 213*W), ("rows 214 to 1,299", 213*W, N)):
    h = np.exp(1j*hue(G)); ok = has & (np.ptp(G, 1) > 12)
    r = []
    for w in (1376, 1300, 1344, 1408, 1000): i = np.arange(a+w, b); i = i[ok[i] & ok[i-w]]; r.append(f"{w}: {np.real(h[i]*np.conj(h[i-w])).mean():+.3f}")
    print(name, "| agreement of the hue with the pixel above, by width |", ", ".join(r))
A = F.reshape(H, W, 3); Image.fromarray(np.clip(A.round(), 0, 255).astype("u1")).save(D+"breadth-flat.png")
m = np.median(F, 0); B = np.clip(128+(A-m)*2.6, 0, 255).astype("u1"); Image.fromarray(B).save(D+"breadth-flat-stretched.png")
