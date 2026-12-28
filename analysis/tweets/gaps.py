#!/usr/bin/env python3
"""What happened at the missing numbers? Usage: gaps.py depth.json nil.html nil.txt
If a number was tried and failed, the pause around it is about two timer ticks; if it was never tried, one."""
import collections, json, re, sys
import numpy as np
ms = lambda i: (int(i) >> 22) + 1288834974657
D = [(int(re.search(r"(\d+)\s+http", x["text"])[1]), ms(x["id"]), x["extended_entities"]["media"][0]["video_info"]["duration_millis"]) for x in json.load(open(sys.argv[1], encoding="utf-8"))]
N = [(int(n), ms(t), 0) for n, t in re.findall(r"</td><td>(\d+)</td>.*?status/(\d+)'", open(sys.argv[2], encoding="utf-8", errors="replace").read())]
for name, R in (("DEPTH", D), ("NIL", N)):
    R.sort(key=lambda r: r[1]); c = collections.defaultdict(list)
    n = np.array([r[0] for r in R]); t = np.array([r[1] for r in R]) / 1000; g = np.diff(t); k = np.diff(n)
    local = np.array([np.median(g[max(0, i - 15):i + 16]) for i in range(len(g))])
    print(f"\n{name}: pause as a multiple of the usual one nearby, by how many numbers are skipped")
    for j in sorted(set(k)):
        r = (g / local)[k == j]; print(f"  skip {j-1}: {len(r)} times, median {np.median(r):.2f}, 10-90% {np.percentile(r,10):.2f}-{np.percentile(r,90):.2f}")
    print("  no number skipped but pause 1.7-2.3x:", int(((k == 1) & (g / local > 1.7) & (g / local < 2.3)).sum()))
    print("  missing numbers:", sorted(set(range(n.max() + 1)) - set(n.tolist()))[:60])
    step = [i for i in range(40, len(g) - 40) if abs(np.median(g[i:i + 40]) - np.median(g[i - 40:i])) > 1]
    runs = [i for q, i in enumerate(step) if q == 0 or i - step[q - 1] > 40]; print("  timer changes near numbers:", [(int(n[i]), round(float(np.median(g[i-40:i])), 1), round(float(np.median(g[i:i+40])), 1)) for i in runs][:30])
s = [r[0] for r in D if r[2] == 2000]; print("\nDEPTH clips of 2,000 ms:", s[:130], "\n differences:", np.diff(s)[:60].tolist())
T = re.sub(r"\s", "", open(sys.argv[3], encoding="utf-8").read()); have = {r[0] for r in N}; hi = max(have)
b = {i for i, c in enumerate(T[:hi + 1]) if c == "-"}; a = set(range(hi + 1)) - have
print("\nNIL transcript length", len(T), "| blanks up to", hi, ":", len(b), "| missing tweets:", len(a), "| both:", len(a & b))
