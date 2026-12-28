"""Step 1, second half: which search pieces lie on one line? usage: PYTHON -B lines.py OUT.tsv ..."""
import sys, csv, collections
for f in sys.argv[1:]:
    g = collections.defaultdict(list); n = set()
    for ch, r, t, d, ph, q, p in csv.reader(open(f), delimiter="\t"):
        ch, r, t, d, p = int(ch), int(r), int(t), int(d), int(p); n.add((ch, r, t, d)); g[ch, r, d].append((p - r * t if d > 0 else p + r * (t + 4), t, float(q), float(ph), p))
    print(f.split("/")[-1], len(n), "pieces tried (side, speed, place, direction)"); seen = 0
    for k, v in sorted(g.items()):
        v.sort(); i = 0
        while i < len(v):
            j = i
            while j + 1 < len(v) and v[j + 1][0] - v[i][0] <= 3: j += 1
            T = {}
            for c, t, q, ph, p in v[i:j + 1]: T[t] = max(T.get(t, (0,)), (q, c, p))
            if len(T) >= 2: seen += len(T) >= 3; print("  side", "LR"[k[0]], k[1], "a second", "forwards " if k[2] > 0 else "backwards", "constant", v[i][0], "" if len(T) >= 3 else "(two only)", "|", " ".join(f"{t}s:{q[0]:.2f}" for t, q in sorted(T.items())))
            i = j + 1
    print("  LINES of three or more:", seen)
