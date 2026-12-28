"""F: how often do test pictures that were not sharpened pass the rule of A?   nice PY -B analysis/sharpened/falserate.py FOLDERS_WITH_PHOTOGRAPHS > analysis/sharpened/falserate.txt"""
from measure import *
T, _ = load(); j = Judge(T, feats(T, np.ones((250, 250), bool))); o = {}
for i in range(len(T)): p = j.score(j.E[i], j.src[i])[1]; o.setdefault(j.g[i], []).append(any(p[g] >= .1 for g in p if g[0] in "95") and all(p[g] < .03 for g in ("untouched", "noise", "posterised", "dithered", "edges")))
for g, v in o.items(): print(g, "|", len(v), "| passes the rule %.3f" % np.mean(v))
