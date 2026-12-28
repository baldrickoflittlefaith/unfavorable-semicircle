"""Applies the marks of step 4 to step4.txt. Run: python3 -B step4_judge.py"""
import re, statistics as st
D = {}
for l in open("step4.txt"):
    p = l.split(" | ")
    if len(p) > 3: D[p[0], p[1]] = {k: [float(x) for x in v.split("/")] for k, v in re.findall(r"(R near|R far|LR|K|V|T|M|S) (-?[\d./-]+)", p[2])}
N = [v for (n, c), v in D.items() if n.startswith("noise") and c == "vorbis"]; print("Vorbis noise runs:", len(N))
for (n, c), v in D.items():
    if n.startswith("noise"): continue
    o = []
    for k in ("R near", "R far", "LR", "K", "V", "T", "M"):
        s = st.stdev([x for q in N for x in q[k]]); m = st.mean([x for q in (N if c in ("vorbis", "as held") else [D["noise1", c]]) for x in q[k]])
        if max(v[k]) > m + 5 * s: o.append(f"{k} {max(v[k])} (mark {m + 5 * s:.2f})")
    print(f"{n}, {c}: raised: {', '.join(o) or 'nothing'}; slope {v['S']}")
