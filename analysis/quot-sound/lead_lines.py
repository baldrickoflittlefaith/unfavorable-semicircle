"""If only every second character of QUOT's text is heard, a line seen with its return shows the odd characters and one seen with its line feed the even ones. Every line is then a six-character group repeated k times,
and another repeated m times. Averages the values at each of the twelve places.   python lead_lines.py VIDEO"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np; V = sys.argv[1]; sys.argv[1:] = [V, V, V, '/tmp']; import quot_read as q
y = q.hold_tops(q.undo_filter(q.load(V)))[0]; v = y[0::480][:1038] * 128
L = []; cur = []
for z in v:
    if abs(z - 13) < 1.5 or abs(z - 10) < 1.5: L.append((np.array(cur), "odd" if z > 11.5 else "even", z)); cur = []
    else: cur.append(z)
U = {"odd": ([116, 68, 111], [69, 98, 115]), "even": ([97, 105, 110], [115, 32, 99])}; P = {(k, u): [] for k in U for u in (0, 1)}; km = []; bad = 0
for c, k, z in L:
    n = len(c) // 3
    if len(c) % 3 or n < 2: km.append("?"); bad += 1; continue
    e, a = min((np.abs(c - np.concatenate([U[k][0]] * a + [U[k][1]] * (n - a))).mean(), a) for a in range(1, n))
    if e > 1.5: km.append("?"); bad += 1; continue
    km.append((a, n - a)); c = c.reshape(-1, 3); P[k, 0] += list(c[:a]); P[k, 1] += list(c[a:])
print(len(L), "line ends,", bad, "lines that do not fit; repeats of the two groups, line by line:", km)
for key, p in P.items(): p = np.array(p); print(key, len(p), "groups, middle value", np.round(np.median(p, 0), 2), "spread", np.round(p.std(0), 2), "error of the middle", np.round(1.25 * p.std(0) / len(p) ** .5, 2))
print("line ends:", {k: np.round(np.median([z for c, q, z in L if q == k]), 2) for k in U}, "wanted 13 and 10")
