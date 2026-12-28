"""Which numbers are in MWire's picture? Description after T1c. PYTHON -B analysis/reddit-reading/which.py > analysis/reddit-reading/which.txt"""
import csv, numpy as np
z = np.load("analysis/reddit-reading/lost-dots-of-49999.npz"); n, x, y, l = z["number"].astype(int), z["x"], z["y"], z["level"]
M = np.zeros((50, 50))
for r in csv.DictReader(open("analysis/brill-lost-dots/lost-dots.csv")): M[int(r["row"]), int(r["column"])] = 1
hit = M[y, x]
for a in range(30600, 33000, 100):
    k = (n >= a) & (n < a + 100) & (l >= 60); print(a, k.sum(), "dots", round(hit[k].mean(), 2))
k = l >= 60; v = {}
for m, h in zip(n[k], hit[k]): v.setdefault(m, []).append(h)
full = sorted(m for m, h in v.items() if len(h) >= 5 and min(h) == 1); r = [m for m in full if 31000 <= m <= 32700]
print("videos with 5 or more strong dots, all of them shown, by hundreds:", {a: sum(a <= m < a + 100 for m in full) for a in range(30600, 33000, 100)})
print("in steps of 10 near the edges (share shown):", [(a, round(hit[(n >= a) & (n < a + 10) & (l >= 60)].mean(), 2)) for a in list(range(31740, 31830, 10)) + list(range(32050, 32130, 10))])
from PIL import Image, ImageDraw
def places(a, b):
    m = np.zeros((50, 50)); k = (n >= a) & (n <= b) & (l >= 30); m[y[k], x[k]] = 1; return m
a, b = [int(q) for q in (31795, 32084)]
s = max(((np.corrcoef(places(p, q).ravel(), M.ravel())[0, 1], p, q) for p in range(31700, 31860, 5) for q in range(32050, 32130, 5))); print("best block of any length, dots of 30 levels or more:", s[1], "to", s[2], "likeness %.3f" % s[0])
m = places(s[1], s[2]); print("places: MWire", int(M.sum()), "| long video", int(m.sum()), "| both", int((M * m).sum()), "| by luck", round(M.sum() * m.sum() / 2500)); print("numbers of the block shown by the long video:", len(set(n[(n >= s[1]) & (n <= s[2])].tolist())), "of", s[2] - s[1] + 1)
c = np.zeros((50, 50, 3), np.uint8); c[(M == 1) & (m == 1)] = (255, 255, 255); c[(M == 1) & (m == 0)] = (230, 120, 30); c[(M == 0) & (m == 1)] = (60, 120, 230)
g = lambda q: np.kron(q, np.ones((8, 8, 1), np.uint8)); w = lambda q: np.repeat((q * 255).astype(np.uint8)[..., None], 3, 2); gap = np.full((400, 14, 3), 128, np.uint8)
Image.fromarray(np.concatenate([g(w(M)), gap, g(w(m)), gap, g(c)], 1)).save("analysis/reddit-reading/lost-dots-two-witnesses.png")
