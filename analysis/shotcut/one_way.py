"""one_way.py: mark 2 of CHECKS.txt, from the measurements already saved in analysis/file-habits. Which works cannot be a plain export by Shotcut?
Run from the project folder: python3 -B analysis/shotcut/one_way.py > analysis/shotcut/one_way.txt"""
import collections, csv
H = "analysis/file-habits/"; P = {r["path"]: r for r in csv.DictReader(open(H + "probe.tsv"), delimiter="\t")}
W = collections.OrderedDict(); same = collections.Counter()
for r in csv.DictReader(open(H + "measures.tsv"), delimiter="\t"):
    q = P.get(r["path"], {}); d = float(r["alen"] or 0) - float(r["vlen"] or 0); codec = q.get("acodec", "?")
    t = ("no sound in this copy, not counted" if not r["ach"] else "one channel" if r["ach"] == "1" else "lengths differ" if abs(d) > .1 else "passes")
    W.setdefault((r["account"], r["work"]), []).append((t, d, r["path"].rsplit(".", 1)[-1], r["sound"]))
    if r["ach"] == "2" and r["lr"] and float(r["lr"]) > .99: same[codec, r["path"].rsplit(".", 1)[-1]] += 1
print("copies with two equal channels that were kept as two, by sound format:", dict(same))
T = collections.Counter()
for (a, w), v in W.items():
    c = collections.Counter(x[0] for x in v); left = c["passes"]; tried = len(v) - c["no sound in this copy, not counted"]; k = "not judged" if not tried else "all pass" if left == tried else "none passes" if not left else "some pass"; T[a, k] += 1
    print(a, w, k, dict(c), "sound minus picture %.2f to %.2f s" % (min(x[1] for x in v), max(x[1] for x in v)), "/".join(sorted({x[2] for x in v})), "/".join(sorted({x[3] for x in v})), sep="\t")
print("\nworks by account:"); [print(" ", *k, n) for k, n in sorted(T.items())]
