"""The control of map.py: places a third and two thirds of a block later.   PY map_control.py WORK > map_control.txt"""
from common import *; import map as mp; from scipy.signal import butter, sosfiltfilt
src = open(H + "/library.py").read(); exec(src[src.index("F = np"):src.index("banks =")].replace("SH = np.arange(-2, 2.01, .25)", "SH = np.arange(-1, 1.01, .25)")); X = pieces(1); O = []
for off in (1 / 3, 2 / 3):
    D = bank(F, off)[0]; S = np.zeros((2, NB, len(ms)), "f4")
    for v in X:
        for d in (0, 1): np.maximum(S[d], v[d] @ D.T, out=S[d])
    O.append(S)
del D, X; E = np.stack(O); del O; s = np.sqrt((E ** 2).mean((0, 1, 3)))[None, None, :, None]; w = mp.way(np.minimum(E ** 2 / (2 * s ** 2), 12) - .5); r = []
for k, q in enumerate(w):
    if q is None: continue
    l = (q[0], q[1], ms[q[2]] - k * (1 - 2 * q[1])); z = float(E[q[0], q[1], k, q[2]])
    if r and r[-1][0] == l and r[-1][2] == k - 1: r[-1][2] = k; r[-1][3].append(z)
    else: r.append([l, k, k, [z]])
g = [v for v in r if np.mean(v[3]) >= .08]; print(f"control: {len(r)} runs with {sum(len(v[3]) for v in r)} blocks; mean likeness 0.08 or more: {len(g)} runs with {sum(len(v[3]) for v in g)} blocks; longest run {max(len(v[3]) for v in r)}")
for l, a, b, z in r: print("  ", a, b, "+-"[l[1]], f"{np.mean(z):.3f}")
