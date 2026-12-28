"""Each run by itself, against the best other line.   PY judge.py WORK > judge.txt ; placed.tsv"""
from common import *; import map as mp; from collections import defaultdict; from scipy.signal import butter, sosfiltfilt
ms = mp.ms; NM = len(ms); lib = open(H + "/library.py").read(); g1 = {}
exec(lib[lib.index("F = np"):lib.index("banks =")].replace("SH = np.arange(-2, 2.01, .25)", "SH = np.arange(-1, 1.01, .25)"))
OFF = (0, .9104, 1 / 3, 2 / 3)
RR = [tuple(map(float, l.split()[1:])) for l in open(H + "/map_runs.txt")]
def means(E, a, b):
    """mean of every line over blocks a..b; E[dir, k, m]; index = place of block a"""
    n = b - a + 1; o = np.full((2, NM), -1.); 
    for d in (0, 1):
        s = np.zeros(NM); 
        for i in range(n):
            v = E[d, a + i]; q = np.full(NM, 0., "f4")
            if d == 0: q[:NM - i] = v[i:]
            else: q[i:] = v[:NM - i]
            s += q
        o[d] = s / n
    return o
def judge(get, runs, label):
    res = {r: [0., 0., ""] for r in runs}
    for off in OFF:
        E = get(off)
        for r in runs:
            a, b, u, v, d = r; O = means(E, int(a), int(b)); cl = u % 1 > .5
            if abs(off - (.9104 if cl else 0)) < .01:
                i = int(round(u - off)) - ms[0]; res[r][0] = O[int(d), i]; O[int(d), max(0, i - 1):i + 2] = -1
            j = np.unravel_index(O.argmax(), O.shape)
            if O[j] > res[r][1]: res[r][1] = float(O[j]); res[r][2] = f"{'+-'[j[0]]} {ms[j[1]] + off:.2f}"
        del E
    return res
def right(off):
    if off in (0, .9104): return np.load(W + ("Sa1.npy" if off == 0 else "Sb1.npy")).astype("f4")
    D = bank(F, off)[0]; S = np.zeros((2, NB, NM), "f4")
    for v in X:
        for d in (0, 1): np.maximum(S[d], v[d] @ D.T, out=S[d])
    return S
if __name__ == "__main__":
    X = pieces(1); res = judge(right, RR, "R"); P = {}
    for l in list(open(H + "/pairs.tsv"))[1:]:
        s, _, k, j, d, z, lag = l.split()
        if s == "R" and float(z) >= .8: P.setdefault(int(k), []).append((int(j), int(d)))
    pl = lambda r, k: (round(r[2] + (k - r[0]) * (1 - 2 * r[4]), 2), int(r[4])); ofb = {k: r for r in RR for k in range(int(r[0]), int(r[1]) + 1)}
    state = {r: "PROVEN" if v[0] >= 1.25 * v[1] else "" for r, v in res.items()}; conf = {}
    for r in RR:
        c_ = 0
        for k in range(int(r[0]), int(r[1]) + 1):
            m, d = pl(r, k); c_ += any(j in ofb and ofb[j] != r and state[ofb[j]] == "PROVEN" and abs(pl(ofb[j], j)[0] - m) < .01 and (pl(ofb[j], j)[1] == d) == (e > 0) for j, e in P.get(k, []))
        conf[r] = c_ / (r[1] - r[0] + 1)
    for r, v in res.items():
        if not state[r]: state[r] = "LIKELY" if v[0] >= 1.05 * v[1] or conf[r] >= .5 else "OPEN"
    f = open(H + "/placed.tsv", "w"); print("first last source_first source_last turned state", file=f); t = defaultdict(int); t20 = defaultdict(int)
    for r in RR:
        v = res[r]; n = int(r[1] - r[0] + 1); t[state[r]] += n; t20[state[r]] += sum(k >= (1200 - P0) / B for k in range(int(r[0]), int(r[1]) + 1)); print(f"right {r[0]:.0f}-{r[1]:.0f} ({n}) {'+-'[int(r[4])]} source {r[2]:.2f} to {r[3]:.2f}: likeness {v[0]:.3f}, best other line {v[1]:.3f} ({v[2]}), ratio {v[0] / v[1]:.2f}; equal to blocks of proven runs {conf[r]:.0%}: {state[r]}"); print(*[int(r[0]), int(r[1]), f"{r[2]:.4f}", f"{r[3]:.4f}", int(r[4]), state[r]], file=f)
    print("right side, blocks:", dict(t), "of", NB, "; after 20:00:", dict(t20), "of", sum(k >= (1200 - P0) / B for k in range(NB)))
