"""How much of UPRIGHT's rest repeats between its two copies and its two halves, away from the bars. python -B ceiling.py RAR WORK > ceiling.txt"""
from lib2 import *
r = {c: [clean(q[keep]) for q in z[c + "_R"]] for c in ("WebM", "MP4")}; ex = lambda a, b: co(a, b) * abs(co(a, b))
print(f"{keep.sum()} pixels away from the bars; rest there, spread in levels: " + "; ".join(f"{c} {q[0].std():.1f} and {q[1].std():.1f}" for c, q in r.items()))
for k, n in enumerate(("first half", "second half")): print(f"{n}: likeness of the two copies' rests {co(r['WebM'][k], r['MP4'][k]):.3f}, so one explains {ex(r['WebM'][k], r['MP4'][k]):.3f} of the other")
for c, q in r.items(): g = max(0, q[0] @ q[1] / (q[0] @ q[0])); print(f"{c}: likeness of the halves {co(*q):.3f}; the first half explains {ex(*q):.3f} of the second with the best gain, {1 - ((q[1] - q[0]) ** 2).sum() / (q[1] ** 2).sum():.3f} with gain 1")
