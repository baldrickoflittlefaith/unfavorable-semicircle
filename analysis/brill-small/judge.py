"""Compares controls-size.txt with controls-key.tsv, by the marks of CHECKS.txt.  python3 -B analysis/brill-small/judge.py"""
import re; D = "analysis/brill-small/"
key = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(D + "controls-key.tsv")}; n = dict(per=0, har=0, size=0, B=0, meth=0, methA=0); tot = 0; bad = []
for l in open(D + "controls-size.txt"):
    if l.startswith("c"): k = key[l.strip()[:3]]
    m = re.match(r"  (columns|rows) +(\d+) px, blocks +(\d+), (\w+) +place +\d+  period [\d.]+  ([\d.]+)", l)
    if not m: continue
    w, B, me, s = int(m[2]), int(m[3]), m[4], float(m[5]); true = int(k[3 if m[1] == "columns" else 4]); b = int(k[5])
    if k[1] in ("jpeg", "h264"):
        tot += 1; f = w / B / (true / b); ok = abs(f - 1) < .003 and s >= .2; n["per"] += ok; h = min(abs(f / q - 1) for q in (.5, 1, 2, 4, 8)) < .003; n["har"] += h and s >= .2
        n["size"] += abs(w - true) <= 1; n["B"] += B == b; same = {"area": "nearest"}; n["meth"] += me == k[6]; n["methA"] += same.get(me, me) == same.get(k[6], k[6])
        if not ok or abs(w - true) > 1: bad.append((k[0], m[1], "true", true, b, k[6], "named", w, B, me, s))
    elif s >= .2: print("never enlarged, but named:", k[0], k[1], m[1], w, B, me, s)
print("axes of enlarged pictures", tot, "| size/block right", n["per"], "| that or 1/2, 2, 4, 8 of it", n["har"], "| size right", n["size"], "| block right", n["B"], "| method right", n["meth"], ", nearest and area counted as one", n["methA"]); [print("  ", *b) for b in bad]
