"""map.py RESULT.jsonl NAME_PART CLOCK [GAP]: where rows of a whole number of values lie. Runs of the same length less than GAP (2) seconds apart are joined; a length that is a multiple of a shorter one at the same place is left out."""
import sys, json, judge
c = float(sys.argv[3]); G = float(sys.argv[4]) if len(sys.argv) > 4 else 2
for l in open(sys.argv[1]):
    d = json.loads(l)
    if sys.argv[2] not in d["f"]: continue
    A = {}
    for g in judge.runs(d["R"]):
        w = g["T"]*c/1000; n = round(w)
        if n >= 3 and abs(w-n) < .02*max(1, n/60): A.setdefault(n, []).append((g["a"], g["b"], g["best"]["Z"], g["ch"]))
    O = []
    for n, v in A.items():
        v.sort(); q = list(v[0][:3])+[{v[0][3]}]
        for a, b, z, ch in v[1:]:
            if a <= q[1]+G: q[1] = max(q[1], b); q[2] = max(q[2], z); q[3].add(ch)
            else: O.append((n, *q)); q = [a, b, z, {ch}]
        O.append((n, *q))
    K = [o for o in O if not any(p[0] < o[0] and o[0] % p[0] == 0 and p[1] < o[2] and o[1] < p[2] for p in O)]
    print(d["f"].split("/")[-1], f"clock {c:g}: {len(K)} places"); [print(f"  {a:9.1f} to {b:9.1f} s  {n:4d} values  strength {z:.0f}  {'/'.join(sorted(ch))}") for n, a, b, z, ch in sorted(K, key=lambda o: o[1])]
