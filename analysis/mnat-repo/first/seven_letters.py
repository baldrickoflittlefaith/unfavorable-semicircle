"""Does the pause between uploads depend on the character spoken, and is that the length of the clip?
For BRILL and season 17: the mean pause (without the longest tenth) before and after each character's videos.   python3 -I seven_letters.py PROJECT [lengths.tsv]"""
import csv, sys, os, numpy as np
V = {}
for r in csv.DictReader(open(sys.argv[1] + "/analysis/videos.csv", encoding="utf-8")):
    if r["number"].isdigit() and len(r["char"]) == 1:
        k = "BRILL" if r["series"] == "brill" else "season " + r["season"] if r["season"] in ("17", "16", "7", "10") else None
        if k: V.setdefault(k, []).append((int(r["number"]) if k == "BRILL" else int(r["time_utc_epoch"]), int(r["time_utc_epoch"]), r["char"], r["path"]))
LEN = dict((a, float(b)) for a, b in (l.split("\t")[:2] for l in open(sys.argv[2]))) if len(sys.argv) > 2 else {}
for k, v in V.items():
    v.sort(); t = np.array([x[1] for x in v]); n = np.array([x[0] for x in v]); c = np.array([x[2] for x in v]); d = np.diff(t).astype(float); ok = (d > 0) & (d < 60) & ((np.diff(n) == 1) if k == "BRILL" else True)
    A = sorted(set(c)); print(k, len(v), "middle pause", np.median(d[ok]))
    for nm, z in (("pause since the video before", c[1:]), ("pause until the next video", c[:-1])):
        m = np.array([np.sort(d[ok & (z == a)])[: int(.9 * (ok & (z == a)).sum())].mean() for a in A]); e = np.array([d[ok & (z == a)].std() / max(1, (ok & (z == a)).sum()) ** .5 for a in A]); o = np.argsort(m); print("  ", nm, " ".join(f"{A[i]}:{m[i]:.2f}" for i in o), "| error of one about %.2f" % np.median(e))
        if LEN: l = np.array([LEN[a] for a in A]); s = np.array([a in "1489FVX" for a in A]); print("      with the clip's length: correlation %.3f; the seven %.2f s, the others %.2f s" % (np.corrcoef(l, m)[0, 1], m[s].mean(), m[~s].mean()), "; without the seven: %.3f" % np.corrcoef(l[~s], m[~s])[0, 1] if (~s).sum() > 3 else "")
