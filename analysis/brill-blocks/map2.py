"""The map with uncapped evidence, right side.   PY map2.py WORK > map3.txt (map2.txt: jump 25, all places) ; map_runs.txt (for judge.py), map2.tsv"""
from common import *; import map as mp, judge as jd
ms = mp.ms; jd.X = None
def go(offs):
    E = np.stack([jd.right(o) for o in offs]); mp.JUMP = 45.; V = 100 * (E - .05); V[:, :, :, ms < -1] = -50; w = mp.way(V); r = []
    for k, q in enumerate(w):
        if q is None: continue
        l = (q[0], q[1], ms[q[2]] - k * (1 - 2 * q[1])); z = float(E[q[0], q[1], k, q[2]])
        if r and r[-1][0] == l and r[-1][2] == k - 1: r[-1][2] = k; r[-1][3].append(z)
        else: r.append([l, k, k, [z]])
    tot = sum(sum(v[3]) for v in r); lp = sum(100 * (sum(v[3]) - .05 * len(v[3])) - 45 for v in r); return r, tot, lp
r, t, lp = go((0, .9104)); f = open(H + "/map_runs.txt", "w"); print(f"map: {len(r)} runs, {sum(len(v[3]) for v in r)} blocks, evidence after the cost of the jumps {lp:.0f}")
for l, a, b, z in r: u = l[2] + a * (1 - 2 * l[1]) + (0, .9104)[l[0]]; v = l[2] + b * (1 - 2 * l[1]) + (0, .9104)[l[0]]; print("RUN", a, b, round(float(u), 4), round(float(v), 4), l[1], file=f); print(f"   {a}-{b} ({b - a + 1}) {'+-'[l[1]]} source {u:.2f} to {v:.2f}, constant {u + a if l[1] else u - a:.2f}, likeness {np.mean(z):.3f}")
f.close(); jd.X = jd.pieces(1); c_, t2, lp2 = go((1 / 3, 2 / 3)); print(f"control (a third, two thirds later): {len(c_)} runs, {sum(len(v[3]) for v in c_)} blocks, longest {max(len(v[3]) for v in c_)}, evidence {lp2:.0f}; ratio {lp / lp2:.2f}")
