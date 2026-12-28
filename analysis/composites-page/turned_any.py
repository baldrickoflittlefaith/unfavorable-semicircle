"""Was test 2 helped by choosing the row length from the same likeness? Added after a reader asked. The turned copies are allowed their best distance
anywhere from half a row to one and a half rows; the list as sent only its one row. Mark: the list is above all 20 copies.
Run from the project folder: OMP_NUM_THREADS=1 nice python3 -B analysis/composites-page/turned_any.py > analysis/composites-page/turned_any.txt"""
from measure import *
print("video | likeness at one row | highest of 20 turned copies, half a row to one and a half")
for n, pat, f, g, w in V:
    if not w: continue
    a = np.concatenate([once(x, f, g) if f else x for x in load(pat)]).mean(1).astype(np.float64); W = int(round(w)); L = int(1.5 * w); r = corr(a, W)
    t = max(curve(turned(a, w), L)[L // 3:].max() for _ in range(20)); print(f"{n} | {r:.3f} | {t:.3f} | {'yes' if r > t else 'NO'}", flush=True)
