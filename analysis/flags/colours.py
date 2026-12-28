"""T5: do the rectangles' colours behave like a list of 3D points?   nice python3 -B analysis/flags/colours.py > analysis/flags/colours.txt   (numpy; about a minute)"""
import sys, glob, re
import numpy as np
sys.path.insert(0, "analysis/flags"); from rects import RH, RN, RG, RD
C = "viewer/composites/"; rng = np.random.default_rng(3); rd = lambda p: np.fromfile(p, np.uint8).reshape(-1, 3); num = lambda p: int(re.search(r"-(\d+)b?\.rgb", p)[1])
ser = lambda s: np.concatenate([rd(p) for p in sorted(glob.glob(C + f"series/{s}-*.rgb"), key=num)])
L = {"DUAL": ser("dual"), "BREADTH": ser("breadth"), "FEND": ser("fend"), "SLIM": ser("slim"), "STEM": rd(C + "one-offs/stem.rgb"), "CULLET": rd(C + "one-offs/cullet.rgb"), "POINT": rd(C + "clips/point.rgb"), "DIAGONAL": rd(C + "one-offs/diagonal.rgb")}
for i in (0, 5, 12): L[f"LOCUS {i}"] = rd(C + f"series/locus-{i}.rgb")
def cone(a):
    a = a.reshape(-1, 3).astype(float); hi, lo = a.max(1), a.min(1); a = a[hi > 40]; hi, lo = a.max(1), a.min(1)
    if len(a) < 50: return "too dark"
    s = 1 - lo / hi; p = np.polyfit(hi, lo, 1); return "highest from %3d to %3d | saturation middle %.2f, tenths %.2f %.2f | lowest = %.3f x highest %+.1f, left over %.1f of a spread of %.1f in the middle channel %.1f" % (*np.percentile(hi, [1, 99]), np.median(s), *np.percentile(s, [10, 90]), *p, (lo - np.polyval(p, hi)).std(), lo.std(), np.median(a, 1).std())
print("1. HOW MANY FREE NUMBERS HAS A COLOUR? (pixels with the highest channel over 40)")
for n, a in (("HARVEST", RH), ("HARVEST in DEPTH", RD[(RD >= 0).all(2)]), ("GOLDEN", RG), ("NODE", RN)): print("  %-17s" % n, cone(a))
for n, a in L.items(): print("  %-17s" % n, cone(a[rng.integers(0, len(a), 7326)]))
print("2. NEIGHBOURING ROWS: middle distance between the averages of rows 1, 2, 3, 5, 10, 20 apart, divided by that of any two rows; and turns: angle between one step and the next (cosine, middle)")
def rows(m):
    e = lambda k: np.median(np.linalg.norm(m[k:] - m[:-k], axis=1)); i, j = np.triu_indices(len(m), 1); q = np.median(np.linalg.norm(m[i] - m[j], axis=1)); d = np.diff(m, axis=0); c = (d[1:] * d[:-1]).sum(1) / (np.linalg.norm(d[1:], axis=1) * np.linalg.norm(d[:-1], axis=1) + 1e-9)
    return " ".join("%.2f" % (e(k) / q) for k in (1, 2, 3, 5, 10, 20)) + " | %.2f" % np.median(c)
for n, a in (("HARVEST", RH), ("GOLDEN", RG), ("NODE", RN)): print("  %-17s" % n, rows(a.mean(1)))
for n, a in L.items():
    q = []
    for _ in range(40):
        W, s = int(rng.integers(300, 4000)), int(rng.integers(1, 5))
        if 99 * W + 74 * s >= len(a): W = max(50, (len(a) - 74 * s) // 100)
        t = int(rng.integers(0, len(a) - 98 * W - 73 * s)); w = a[t + np.arange(99)[:, None] * W + np.arange(74)[None] * s].astype(float); q.append([float(v) for v in rows(w.mean(1)).replace("|", "").split()] + [(w - w.mean(1, keepdims=True)).std() / w.std()])
    print("  %-17s" % n, " ".join("%.2f" % v for v in np.median(q, 0)[:6]), "| %.2f" % np.median(q, 0)[6], "| inside-row share of the spread, middle and tenths %.2f %.2f %.2f" % (np.median([v[7] for v in q]), *np.percentile([v[7] for v in q], [10, 90])))
for n, a in (("HARVEST", RH), ("GOLDEN", RG)): print("  %-17s inside-row share of the spread %.2f" % (n, (a - a.mean(1, keepdims=True)).std() / a.std()))
print("3. SPACING OF CHANGES INSIDE ROWS: likeness of the amount of change with itself 1 to 24 columns on (0 = none), after each row's and column's average is taken off; and the most in 200 mixings of each row's columns")
def spacing(a):
    c = np.sqrt(np.abs(np.diff(a, axis=1)).max(2)); c = c - c.mean(1, keepdims=True) - c.mean(0) + c.mean(); f = lambda c: np.array([(c[:, k:] * c[:, :-k]).mean() for k in range(1, 25)]) / (c ** 2).mean()
    return f(c), max(np.abs(f(rng.permuted(c, axis=1))).max() for _ in range(200))
dd = np.where((RD >= 0), RD, RH)
for n, a in (("HARVEST", RH), ("DEPTH's copy", dd), ("average of both", (RH + dd) / 2), ("GOLDEN", RG)): v, m = spacing(a); print("  %-17s" % n, " ".join("%+.2f" % x for x in v), "| mixed at most %.2f" % m)
print("4. HARVEST'S ROWS: likeness of the row averages with themselves 1 to 60 rows on"); m = RH.mean(1); m = m - m.mean(0); print("  brightest channel:", " ".join("%+.2f" % np.corrcoef(RH.mean(1).max(1)[k:], RH.mean(1).max(1)[:-k])[0, 1] for k in range(1, 61)))
import colorsys
hv = np.array([colorsys.rgb_to_hsv(*(c / 255)) for c in RH.mean(1)]); print("  hue in degrees, row by row:", ((hv[:, 0] * 360 + 180) % 360 - 180).round().astype(int).tolist())
