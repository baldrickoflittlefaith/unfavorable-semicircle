"""Tests of the map.   PY check_map.py WORK > check_map.txt"""
from common import *; import map as mp; from collections import defaultdict
rg = np.random.default_rng(5); ms = mp.ms; rows = [l.split() for l in open(H + "/map.tsv")][1:]
mR = [None if r[1] == "-" else (round(float(r[1]) % 1 > .5), "+-".index(r[2]), float(r[1])) for r in rows]; mL = [None if r[5] == "-" else (round(float(r[5]) % 1 > .5), "+-".index(r[6]), float(r[5])) for r in rows]
def runs(m):
    o = []
    for k, q in enumerate(m):
        if q is None: continue
        s = 1 - 2 * q[1]
        if o and o[-1][3] == q[1] and o[-1][1] == k - 1 and abs(m[k - 1][2] + s - q[2]) < .01: o[-1][1] = k
        else: o.append([k, k, q[2], q[1]])
    return [(a, b, u, u + (b - a) * (1 - 2 * d), d) for a, b, u, d in o]
VR, ER = mp.evidence(1); VL, EL = mp.evidence(0); at = lambda q: (q[0], q[1], int(round(q[2] - .9104 * q[0])) - ms[0])
# true runs: mean likeness 0.08 or more
RR = [r for r in runs(mR) if np.mean([ER[at(mR[k])[0], at(mR[k])[1], k, at(mR[k])[2]] for k in range(r[0], r[1] + 1)]) >= .08]; print("runs kept (mean likeness 0.08 or more):", len(RR), "with", sum(r[1] - r[0] + 1 for r in RR), "blocks")
keep = np.zeros(NB, bool)
for r in RR: keep[r[0]:r[1] + 1] = True
# equal blocks
P = defaultdict(dict)
for l in list(open(H + "/pairs.tsv"))[1:]:
    s, _, k, j, d, z, lag = l.split(); P[s][int(k), int(j), int(d)] = float(z)
same = near = 0; ns = nn = 0; key = defaultdict(list)
for k in range(NB):
    if keep[k]: key[mR[k][0], round(mR[k][2])].append(k)
z = []; z2 = []
for (c_, m), v in key.items():
    for k in v:
        for j in v:
            if j != k: z.append(P["R"].get((k, j, 1 if mR[k][1] == mR[j][1] else -1), 0))
        for h in range(1, 6):
            for j in key.get((c_, m + h), []): z2.append(max(P["R"].get((k, j, 1), 0), P["R"].get((k, j, -1), 0)))
z = np.array(z); z2 = np.array(z2); print(f"pairs put on one source place: {len(z)}, of them LIKE (0.8) {np.mean(z >= .8):.1%}, 0.9: {np.mean(z >= .9):.1%}; pairs 1 to 5 places apart: {len(z2)}, LIKE {np.mean(z2 >= .8):.1%}")
g = n = 0; bad = []
for (k, j, d), v in P["R"].items():
    if v >= .9 and keep[k] and keep[j]:
        n += 1; ok = abs(mR[k][2] - mR[j][2]) < .01 and (mR[k][1] == mR[j][1]) == (d > 0); g += ok
        if not ok: bad.append((k, j, d, v, mR[k][2], mR[j][2]))
print(f"EQUAL pairs on the right with both in the map: {n}; same source place and right direction {g} = {g / n:.1%}; others lie", sorted(abs(b[4] - b[5]) for b in bad)[:12], "... places apart")
u = [sum(1 for q in key.values() if len(q) == i) for i in range(1, 6)]; print("distinct source places heard:", len(key), "; heard once, twice, ...:", u)
# left against right
a = [k for k in range(NB) if keep[k] and mL[k] is not None and mL[k][1:] == mR[k][1:]]; print("left side, searched alone: same place and direction as the right in", len(a), "of", keep.sum(), "; by part:", *[f"part {p + 1}: {sum(mR[k][0] == p for k in a)} of {sum(keep[k] and mR[k][0] == p for k in range(NB))}" for p in (0, 1)])
lz = {p: np.median([EL[at(mR[k])[0], at(mR[k])[1], k, at(mR[k])[2]] for k in range(NB) if keep[k] and mR[k][0] == p]) for p in (0, 1)}; rz = {p: np.median([ER[at(mR[k])[0], at(mR[k])[1], k, at(mR[k])[2]] for k in range(NB) if keep[k] and mR[k][0] == p]) for p in (0, 1)}; print("middle likeness of the library at the right side's places: left", {p + 1: round(float(v), 3) for p, v in lz.items()}, "right", {p + 1: round(float(v), 3) for p, v in rz.items()})
for d, nm in ((1, "forwards"), (-1, "turned")):
    v = [P["L"].get((k, j, d), 0) for (k, j, e), q in P["R"].items() if e == d and q >= .95]; print(f"pairs equal at 0.95 on the right, {nm}: {len(v)}; on the left 0.8 or more: {np.mean(np.array(v) >= .8):.1%}")
# unturned sound under the turned one
q = [(k, k + 0) for k in range(NB) if keep[k] and mR[k][1] == 1]; d0 = np.array([ER[0, 0, k, k - ms[0]] for k, _ in q]); dc = np.array([[ER[0, 0, k, k - ms[0] + h] for h in range(5, 105)] for k, _ in q]); print(f"turned blocks: library also heard forwards at the place of the clock: mean {d0.mean():.4f}, at 100 other places {dc.mean():.4f}, highest of these means {dc.mean(0).max():.4f}")
f = [r for r in RR if r[4] == 0 or 1]; print("runs that play a later source place than the output place:", [(r[0], r[1], round(r[2], 2), round(r[3], 2)) for r in RR if min(r[2], r[3]) > r[1]])
# adjoining runs
def adj(S): return sum(1 for a in S for b in S if a is not b and a[4] == b[4] and abs(a[3] + (1 - 2 * a[4]) - b[2]) < .01)
real = adj(RR); lim = {0: (-1, 872), 1: (1195, 1534)}; null = []
for _ in range(1000):
    S = []
    for a, b, u, v, d in RR:
        p = int(u % 1 > .5); L = b - a; lo, hi = lim[p]; s = rg.integers(lo, hi - L + 1) + .9104 * p; S.append((a, b, s + L if d else s, s if d else s + L, d))
    null.append(adj(S))
print(f"run ends that adjoin the beginning of another run: {real}; 1,000 random sets: mean {np.mean(null):.2f}, highest {max(null)}")
# period of the directions
s = np.array([0 if not keep[k] else 1 - 2 * mR[k][1] for k in range(NB)], float); F = np.abs(np.fft.rfft(s - s.mean())); L = [s[r[0]:r[1] + 1] for r in RR]; h = []
for _ in range(1000): v = np.concatenate([L[i] for i in rg.permutation(len(L))]); h.append(np.abs(np.fft.rfft(v - v.mean()))[1:].max())
print(f"strongest period of the directions: {NB / (1 + F[1:].argmax()):.0f} blocks, strength {F[1:].max():.0f}; random orders of the runs reach it in {np.mean(np.array(h) >= F[1:].max()):.1%}")
# even blocks only
w = mp.way(np.stack([VR[:, :, 0::2, 0::2][:, :, :, :]] * 1)[0]) if False else None
np.save(W + "keep.npy", keep)
for r in RR: print("RUN", *[round(float(v), 4) for v in r])
