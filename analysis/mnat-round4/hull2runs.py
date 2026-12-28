"""hull2runs.py HULL2B.npy WORDS.tsv ENGINE.txt : the runs of small letters in HULL's second piece, with the nearest public words"""
import sys, re, collections, numpy as np
from hull2 import R
b = np.load(sys.argv[1])[1]; a = int((18.31859 - 15.95) * R); L = collections.defaultdict(set)
for l in open(sys.argv[2]):
    w = l.split("\t")[0]
    if w.isascii() and w.isalpha(): L[len(w)].add(w.lower())
eng = set(w.lower() for w in open(sys.argv[3]).read().split())
for w in eng | {"paddle", "addle", "speed", "peed"}: L[len(w)].add(w)
def near(v):
    c = sorted(L[len(v)])
    if not c: return []
    D = v[None] - np.array([list(w.encode()) for w in c], float); alt = np.where(np.arange(len(v)) % 2, -1., 1.); k = np.clip(D @ alt / len(v), -6, 6); e = np.sqrt(((D - k[:, None] * alt) ** 2).mean(1)); o = np.argsort(e)[:3]; return [(c[i], round(e[i], 2)) for i in o]
for m in re.finditer("1{4,}", "".join("1" if 88 < q < 127 else "0" for q in b)):
    u, v = m.span(); q = b[u:v]; n = v - u; out = near(q) if n <= 20 else []
    if n > 5 and (not out or out[0][1] > 1.2):      # split in two words
        s = min(((near(q[:k]) or [("", 99)])[0] + (near(q[k:]) or [("", 99)])[0] for k in range(3, n - 2)), key=lambda t: max(t[1], t[3]), default=None)
        if s and max(s[1], s[3]) < 1.0: out = [("%s+%s" % (s[0], s[2]), max(s[1], s[3]))] + out[:1]
    print("%5d %7.3f s %2d signs, before %3.0f behind %3.0f  %s" % (u, 18.31859 + (u - a) / R, n, b[u - 1], b[v] if v < len(b) else 0, out if out and out[0][1] < 2 else "no public word"))
