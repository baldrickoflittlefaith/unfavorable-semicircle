"""Rank pairs from share2.py after removing each picture's own tendency to score high (its median over all partners).
Usage: sharetable.py FILE.tsv [N]"""
import sys, statistics as st, math
rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[1]) if not l.startswith("#")]; rows = [r for r in rows if r[0] != "nan"]
print(open(sys.argv[1]).readline().strip()); z = {tuple(sorted(r[1:3])): float(r[0]) for r in rows}; med = st.median(z.values())
own = {n: st.median(v for k, v in z.items() if n in k) for n in {x for k in z for x in k}}
adj = sorted(((float(r[0]) - own[r[1]] - own[r[2]] + med, r) for r in rows), reverse=True, key=lambda t: t[0]); v = [a for a, _ in adj]
m = st.median(v); sd = 1.48 * st.median(abs(a - m) for a in v); print(f"after correction: median {m:.2f}, spread {sd:.2f}; expected highest of {len(v)} unrelated pairs about {m + sd * math.sqrt(2 * math.log(len(v))):.1f}")
for a, r in adj[:int(sys.argv[2]) if len(sys.argv) > 2 else 20]: print(f"{a:.1f}", "raw", " ".join(r))
