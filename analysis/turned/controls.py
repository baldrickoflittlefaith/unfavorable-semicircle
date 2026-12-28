"""C of CHECKS.txt. nice PY -B analysis/turned/controls.py > analysis/turned/controls.txt      Pictures turned here are made by this project."""
import sys, csv; sys.path[:0] = ["analysis/turned"]
from measure import *; from pictures import pictures
from collections import Counter
rng = np.random.default_rng(5); P = pictures(); R = {r["picture"]: r for r in csv.DictReader(open("analysis/turned/directions.tsv"), delimiter="\t")}
def turn(a, ang):
    "nearest pixel; the largest upright square inside"
    a = fill(a); H, W = a.shape[:2]; t = np.deg2rad(ang); n = int(min(H, W) / (abs(np.cos(t)) + abs(np.sin(t)))) - 2; y, x = np.mgrid[:n, :n] - (n - 1) / 2
    X = x * np.cos(t) - y * np.sin(t) + (W - 1) / 2; Y = x * np.sin(t) + y * np.cos(t) + (H - 1) / 2; return a[np.round(Y).astype(int), np.round(X).astype(int)]
b = R["BROTHER"]; print("C1 BROTHER:", b["class"], "|", b["directions (strength; 1 = even)"], "|", b["strongest near the right angle, first direction taken out (limit)"], "| long detail:", b["long detail"])
def dots(kind, z):
    if kind == 0:
        B = np.array([[0]])
        for _ in range(3): B = np.block([[4 * B, 4 * B + 2], [4 * B + 3, 4 * B + 1]])
        return z > np.tile((B + .5) / 64, (32, 32))
    if kind == 2: return z > rng.random(z.shape)
    z = np.pad(z.copy(), 1); o = np.zeros_like(z)
    for r in range(1, 257):
        for c in range(1, 257): v = z[r, c]; o[r, c] = v > .5; e = v - o[r, c]; z[r, c + 1] += e * 7 / 16; z[r + 1, c - 1] += e * 3 / 16; z[r + 1, c] += e * 5 / 16; z[r + 1, c + 1] += e / 16
    return o[1:-1, 1:-1]
c3 = Counter()
for t in range(20):
    z = gaussian_filter(rng.normal(size=(256, 256)), 6); z = np.clip(.4 + .18 * z / z.std(), 0, 1)
    for k in range(3): c3[(("ordered", "error passed on", "random")[k], run(np.repeat(dots(k, z)[..., None] * 200., 3, 2), rng, 300)[3])] += 1
print("C3 dots:", dict(c3), flush=True)
c5 = Counter(); wrong = 0
for t in range(60):
    z = 12 * gaussian_filter(rng.normal(size=(384, 384)), 1.5) / .19; th = rng.uniform(0, 180); y, x = np.mgrid[:384, :384]
    for _ in range(rng.integers(15, 60)): cy, cx, L = rng.uniform(0, 384), rng.uniform(0, 384), rng.uniform(30, 150); q = np.deg2rad(th); u = (x - cx) * np.cos(q) - (y - cy) * np.sin(q); d = (x - cx) * np.sin(q) + (y - cy) * np.cos(q); z[(abs(u) < L / 2) & (abs(d) < rng.uniform(.6, 2.5))] += 90
    c5[run(np.repeat(z[..., None], 3, 2), rng, 300)[3]] += 1
print("C5 lines in one direction only:", dict(c5), flush=True)
lev = [n for n, r in R.items() if r["class"].startswith("level") and int(r["tile"]) > 16 and n in P]; both = [n for n in lev if R[n]["pairs (sum of departure from 90)"] != "-"]
print("level, tile over 16:", lev, "| with both directions:", both)
def scale(a): return a if max(a.shape[:2]) <= 1000 else a[:1000, :1000]
hit = Counter(); cl = Counter(); one = Counter()
for n in lev:
    for _ in range(4):
        ang = rng.uniform(8, 82); z = turn(scale(P[n]), ang); T, q, ql, c = run(z, rng, 300); ok = "TURNED" in c and any(p[3] and min(dist(q["F"][p[0]][0], ang), dist(q["F"][p[0]][0], ang + 90)) <= 2 for p in q["pairs"]); cl[c] += n in both; hit[n] += ok; one[n] += q is not None and any(min(dist(q["F"][i][0], ang), dist(q["F"][i][0], ang + 90)) <= 2 for i in q["first"])
        print(f"   {n} turned by {ang:.1f} (by this project), {len(z)} wide, tile {T}: {c} | {text(q) if q else ''}", flush=True)
print(f"C2 with both directions: {sum(hit[n] for n in both)} of {4 * len(both)} TURNED at the right angle; at least one direction right {sum(one[n] for n in both)}", dict(hit), dict(cl)); print("   other level pictures (one direction): TURNED", sum(hit[n] for n in lev if n not in both), "of", 4 * (len(lev) - len(both)), "; one direction right", sum(one[n] for n in lev if n not in both))
c4 = Counter()
for n in lev:
    a = fill(scale(P[n])); H, W = a.shape[:2]; f = a.reshape(-1, 3)
    for d in (-2, -1, 1, 2): h = len(f) // (W + d); q = run(f[:h * (W + d)].reshape(h, W + d, 3), rng, 300); c4[q[3]] += 1; print(f"   {n} laid {W + d} wide: {q[3]} | {text(q[1])}", flush=True)
print("C4 wrong widths:", dict(c4))
