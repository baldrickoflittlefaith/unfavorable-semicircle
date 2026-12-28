"""Reads the results of search.py.  hits.py LIMIT RESULTFOLDER
A hit: two neighboring speeds both reach the limit, at overlapping places. Neighboring hits of one word are joined; the strongest is printed with its characters."""
import json, sys
from pathlib import Path
from voice import N, RATE, ROOT, SPEEDS

limit = float(sys.argv[1]); name = {l.split("\t")[0]: l.split("\t")[4].split("/")[-1] for l in (ROOT / "analysis/voice-speeds/sounds.tsv").read_text().splitlines()[1:]}
looks = done = 0; top = []; hits = []
for f in sorted(Path(sys.argv[2]).glob("*.jsonl")):
    L = [json.loads(l) for l in open(f)]; e = L.pop(); looks += e["looks"]; done += e["seconds"]; best = [0., 0.]
    for d in (0, 1):
        at = {}
        for _, k, a, h, b, got in (r for r in L if r[0] == d): at.setdefault(k, []).append((a, h, b, got))
        pair = []
        for k in at:
            for a, h, b, got in at[k]:
                near = [q[1] for j in (k - 1, k + 1) for q in at.get(j, []) if abs(q[3][0][1] - got[0][1]) < N / RATE / SPEEDS[k]]
                pair.append((min(h, max(near, default=0.)), k, a, h, b, got))
        pair.sort(key=lambda p: -p[0]); best[d] = pair[0][0] if pair else 0.; kept = []
        for p in pair:
            if p[0] < limit: break
            if all(abs(p[5][0][1] - q[5][0][1]) > 5 or abs(p[1] - q[1]) > 15 for q in kept): kept.append(p)
        hits += [("backward" if d else "forward", name[e["id"]], e["side"], round(SPEEDS[p[1]], 4), p[0], p[4], " ".join(f"{c}@{t:.1f}s({a:.2f})" for a, t, c in sorted(p[5], key=lambda g: g[1]))) for p in kept]
    top.append((best[1], best[0], name[e["id"]], e["side"], e["looks"]))
print(f"{len(top)} sounds or sides, {done / 3600:.1f} hours, {looks} looks; highest backward mark {max(t[0] for t in top):.2f}")
print("direction\tsoundtrack\tside\tspeed\tmark\tbackward in window\tcharacters, by time")
for h in hits: print(*h, sep="\t")
if len(sys.argv) > 3:
    Path(sys.argv[3]).write_text("soundtrack\tside\tlooks\thighest forward\thighest backward\n" + "".join(f"{n}\t{s}\t{l}\t{f"{f:.2f}" if f else "-"}\t{f"{b:.2f}" if b else "-"}\n" for b, f, n, s, l in sorted(top, key=lambda t: -t[1])))
