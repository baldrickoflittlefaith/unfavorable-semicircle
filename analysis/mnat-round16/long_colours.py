"""Test 3 of CHECKS.txt: does a long video hold a piece of another one's row of colours?   usage: PY -B long_colours.py [plant] > long_colours.txt"""
import glob, os, re, resource, sys; import numpy as np; from collections import defaultdict
resource.setrlimit(resource.RLIMIT_AS, (3 * 10**9,) * 2); ROOT = os.path.dirname(os.path.abspath(__file__)) + "/../../viewer/composites/"; rg = np.random.default_rng(3); STEP = 24
F = [f for f in sorted(glob.glob(ROOT + "**/*.rgb", recursive=True)) if "moth-" not in f and os.path.getsize(f) >= 300 and not re.search(r"/composites/b\w+\.rgb", f)]
nm = lambda f: f[len(ROOT):-4]; fam = lambda s: re.sub(r"[-/]?\d+[ab]?$", "", s) if "season" not in s else s
def closed(a):
    a = a.astype(np.int16); k = np.r_[True, np.abs(np.diff(a, axis=0)).max(1) > 3]; i = np.flatnonzero(k); return a[i], i
V = [closed(np.fromfile(f, np.uint8).reshape(-1, 3)) for f in F]; N = [nm(f) for f in F]
def keys(a, off):                                                           # one number for 4 colours in a row; -1 where a step is too small
    if len(a) < 4: return np.zeros(0, np.int64)
    q = ((a + off) // STEP).astype(np.int64); s = np.abs(np.diff(a, axis=0)).max(1) >= 12; c = q[:, 0] * 144 + q[:, 1] * 12 + q[:, 2]; m = len(a) - 3
    k = ((c[:m] * 1728 + c[1:m + 1]) * 1728 + c[2:m + 2]) * 1728 + c[3:m + 3]; ok = s[:m] & s[1:m + 1] & s[2:m + 2]; k[~ok] = -1; return k
W = np.concatenate([np.full(max(len(a) - 3, 0), n, np.int16) for n, (a, i) in enumerate(V)]); P = np.concatenate([np.arange(max(len(a) - 3, 0), dtype=np.int32) for a, i in V]); OFF = (0, 8, 16)
class Table:
    def __init__(s, off): k = np.concatenate([keys(a, off) for a, i in V]); s.o = np.argsort(k, kind="stable").astype(np.int32); s.k = k[s.o]
def ask(a, me, T, off):                                                     # pairs (query place, target file, target place), at most 30 a key
    k = keys(a, off); l = np.searchsorted(T.k, k, "left"); r = np.searchsorted(T.k, k, "right"); n = np.where((k >= 0) & (r - l <= 30), r - l, 0); q = np.repeat(np.arange(len(k)), n)
    if not len(q): return np.zeros((0, 3), np.int64)
    j = T.o[np.repeat(l, n) + np.arange(len(q)) - np.repeat(np.cumsum(n) - n, n)]; t = W[j].astype(int); p = P[j].astype(int); keep = np.array([me < 0 or FM[x] != FM[me] for x in range(len(N))])[t]; q, t, p = q[keep], t[keep], p[keep]
    good = np.ones(len(q), bool)
    for x in np.unique(t):
        m = np.flatnonzero(t == x); d = np.zeros(len(m), int)
        for e in range(4): d = np.maximum(d, np.abs(a[q[m] + e] - V[x][0][p[m] + e]).max(1))
        good[m] = d <= 8
    return np.stack([q[good], t[good], p[good]], 1)
def runs(h):                                                                # most pairs in order within 400 places, for one target
    h = h[np.lexsort((h[:, 2], h[:, 0]))]; b = (0, 0, 0)
    for q, _, p in h[:: max(1, len(h) // 300)]:
        d1, d2 = h[:, 0] - q, h[:, 2] - p; m = (np.abs(d1) < 400) & (np.abs(d2) < 400) & (np.abs(d2 - d1) <= .35 * np.abs(d1) + 3); n = len(np.unique(h[m][:, 0])); n = min(n, len(np.unique(h[m][:, 2])))
        if n > b[0]: b = (n, int(q), int(p))
    return b
def blocks3(a): m = len(a) // 3 * 3; return a[:m].reshape(-1, 3, 3)[:, ::-1].reshape(-1, 3)
FM = [fam(n) for n in N]; WAY = {"forwards": lambda a: a, "backwards": lambda a: a[::-1], "red and blue exchanged": lambda a: a[:, ::-1], "negative": lambda a: 255 - a, "CONTROL blocks of 3 turned": blocks3}
print(len(F), "files,", len(W), "keys at most"); tab = []
for off in OFF: tab.append(Table(off))
def query(a, me): return np.unique(np.concatenate([ask(a, me, T, o) for T, o in zip(tab, OFF)]), axis=0)
if "plant" in sys.argv:                                                     # pieces of one video, damaged, asked against all: is the piece found at its place?
    big = [n for n in range(len(N)) if len(V[n][0]) > 20000]
    for L in (100, 200, 400):
        for dam in ("one of five left out", "one of five doubled"):
            ok = 0; miss = []
            for _ in range(20):
                n = int(rg.choice(big)); a = V[n][0]; s = int(rg.integers(0, len(a) - L)); x = a[s:s + L]; k = np.arange(L); x = x[k % 5 != 2] if "left" in dam else x[np.sort(np.r_[k, k[2::5]])]
                x = np.clip(x + np.rint(rg.normal(0, 2, x.shape)), 0, 255).astype(np.int16); x = closed(x)[0]; h = query(x, -1); h = h[(h[:, 1] == n)] if len(h) else h; b = runs(h) if len(h) else (0, 0, 0); hit = b[0] >= 6 and abs(b[2] - s) < L + 50; ok += hit
                if not hit: miss.append(N[n])
            print(f"planted: {L} frames, noise of 2 levels, {dam}: {ok} of 20 found; missed in", *miss, flush=True)
    sys.exit()
res = defaultdict(dict)
for n in range(len(N)):
    for w, g in WAY.items():
        h = query(g(V[n][0]), n)
        for t in np.unique(h[:, 1]): b = runs(h[h[:, 1] == t]); res[n, int(t)][w] = b
print("way | video asked | in video | pairs in order | the same, blocks of 3 turned | frame asked, frame there"); out = []
for (n, t), r in res.items():
    c = r.get("CONTROL blocks of 3 turned", (0,))[0]
    for w, b in r.items():
        if "CONTROL" not in w and b[0] >= 6 and b[0] >= 2 * c: i = b[1] if w != "backwards" else len(V[n][0]) - 1 - b[1]; out.append((b[0], w, N[n], N[t], c, int(V[n][1][min(i, len(V[n][1]) - 1)]), int(V[t][1][b[2]])))
for o in sorted(out, reverse=True): print(o[1], "|", o[2], "|", o[3], "|", o[0], "|", o[4], "|", o[5], o[6])
print("highest counts that miss the mark:", *sorted([(b[0], r.get("CONTROL blocks of 3 turned", (0,))[0], w, N[n], N[t]) for (n, t), r in res.items() for w, b in r.items() if "CONTROL" not in w and not (b[0] >= 6 and b[0] >= 2 * r.get("CONTROL blocks of 3 turned", (0,))[0])], reverse=True)[:25], sep="\n  ")
