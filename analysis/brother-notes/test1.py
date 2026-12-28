"""Test 1: the main sample's rhythm in BROTHER 16 and 13, and the phrase of RATE.   python -B test1.py > test1.txt"""
import csv, sys, numpy as np; from pathlib import Path
D = Path(__file__).resolve().parent; rg = np.random.default_rng(4); sys.path.insert(0, str(D.parent / "rate-parts"))
def row(v):
    o = []
    for r in csv.DictReader(open(D / ("shared-%d.tsv" % v)), delimiter="\t"):
        if r["sample"] == "A00" and not any(abs(float(r["seconds"]) - t) < .06 and int(r["semitone"]) == s for t, s in o): o.append((float(r["seconds"]), int(r["semitone"])))
    return sorted(o)
def fit(g, u): return np.abs(g / u - np.round(g / u))
def order(k): p = [4, 4, 4, 5]; return max(np.mean([a == p[(i + s) % 4] for i, a in enumerate(k)]) for s in range(4))
def rule(t, lab):
    g = np.diff(t); best = max(((fit(g, u) < .1).mean() * 1 + order(np.round(g / u)) * 1, u) for u in np.arange(.30, .6001, .0005)); u = best[1]; k = np.round(g / u).astype(int); sh = (fit(g, u) < .1).mean(); o = order(k); m = np.array([order(rg.permutation(k)) for _ in range(10000)])
    print("%s: %d notes, %.2f to %.2f s, beat %.4f s: gaps within 0.1 beat %.2f, order 4 4 4 5 %.2f, mixed orders as good %.4f%s\n   gaps in beats: %s" % (lab, len(t), t[0], t[-1], u, sh, o, (m >= o).mean(), "  HOLDS" if sh >= .8 and o >= .8 and (m >= o).mean() <= .01 else "  does not hold", " ".join("%.2f" % x for x in g / u)))
def low(v): return np.array(sorted({t for t, s in row(v) if s <= 2 and s >= -3}))
def clean(t): return t[np.r_[True, np.diff(t) > .9]]
a, b = clean(low(16)), clean(low(13)); rule(a, "16, whole"); rule(b, "13, whole")
print("Parts by tempo, chosen after the gaps had been seen (exploratory):"); rule(a[(a > 9) & (a < 83)], "16"); rule(a[(a > 88) & (a < 108)], "16"); rule(a[(a > 118)], "16"); rule(b[b < 8], "13"); rule(b[(b > 5.9) & (b < 21)], "13"); rule(b[(b > 22)], "13")
print("notes of the main sample in 13:", " ".join("%d@%.2f" % (s, t) for t, s in row(13)))
j = np.r_[a[a > 165], 180 + b[b < 8]]; print("end of 16 with 13 set behind it at 180.000 s: gaps", " ".join("%.2f" % x for x in np.diff(j)), "s")
import os; os.chdir(D.parent / "rate-parts")
from phrase import score; from compare import row as rrow
R2 = [{q for i, q in s if i == 0} for s in rrow(2)[0]]
for v, t0, t1, u in ((16, 9.6, 83, .4402), (16, 118, 171, .4003), (13, 1.1, 7.6, .3990), (13, 7.5, 29, .4180)):
    o = [(int(round((t - t0) / u)), s) for t, s in row(v) if t0 <= t < t1]; S = [set() for _ in range(o[-1][0] + 1)]; [S[k].add(s) for k, s in o]; top = score(R2, S, np.arange(len(S))[None])[0][0]; occ = [i for i, s in enumerate(S) if s]; per = []
    for _ in range(100):
        q = np.tile(np.arange(len(S)), (100, 1))
        for z in q: z[occ] = rg.permutation(occ)
        per.append(score(R2, S, q)[0])
    per = np.concatenate(per); print("phrase of RATE in %d, %.0f to %.0f s: sum %d (13 = whole phrase, mark 10); pitches exchanged: highest %d, as good %.4f" % (v, t0, t1, top, per.max(), (per >= top).mean()))
