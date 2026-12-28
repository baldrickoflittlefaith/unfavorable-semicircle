"""The round of the main sample's beats.   python -B round35.py > round35.txt"""
import csv, collections, numpy as np; from pathlib import Path; import test1_rows as T
rg = np.random.default_rng(2); D = Path(__file__).resolve().parent
def share(b, L): s = set(b); lo, hi = min(b), max(b); a = {x + L for x in b if x + L <= hi}; c = {x for x in b if x - L >= lo}; return len(a & c) / max(1, len(a | c))
def show(lab, b):
    b = sorted(set(b)); g = np.diff(b); R = {L: share(b, L) for L in range(8, 71)}; o = sorted(R, key=lambda L: -R[L])[:5]; m = []
    for _ in range(2000): q = np.r_[0, np.cumsum(rg.permutation(g))]; m.append(max(share(list(q), L) for L in range(8, 71)))
    print("%s: %d notes; best rounds %s; round of 17: %.2f, of 35: %.2f; highest of mixed gaps %.2f\n   gaps %s" % (lab, len(b), " ".join("%d (%.2f)" % (L, R[L]) for L in o), R[17], R[35], max(m), " ".join(map(str, g))))
P = collections.defaultdict(set)
for r in csv.DictReader(open(D.parent / "rate-parts/melody.tsv"), delimiter="\t"):
    if r["semitone"] == "-1": P[int(r["part"])].add(int(r["beat"]))
for p in (1, 2, 3): show("RATE part %d, notes at -1" % p, P[p])
for a, b, u in ((9.6, 83, .4402), (117.5, 170, .4003)): t = [x for x in T.main16() if a < x < b]; show("BROTHER 16, %.0f to %.0f s" % (a, b), [int(round((x - t[0]) / u)) for x in t])
