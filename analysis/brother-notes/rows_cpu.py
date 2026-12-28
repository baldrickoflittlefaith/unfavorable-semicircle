"""Test 3b with numpy and numba.   python -B rows_cpu.py A,A,.. B,B,.. OUT   needs scores.tsv   (RATE1 = RATE's part 1, read with the samples of 16)"""
import sys, csv, collections, numpy as np; from numba import njit; from pathlib import Path
D = Path(__file__).resolve().parent; S = collections.defaultdict(lambda: collections.defaultdict(list)); [S[r["soundtrack"]][r["voice"]].append((float(r["seconds"]), int(r["semitone"]))) for r in csv.DictReader(open(D / "scores.tsv"), delimiter="\t")]
F = np.exp(np.arange(np.log(.6), np.log(1.67), .004)); K = 12; BW = .05; rg = np.random.default_rng(8); fo = open(D / sys.argv[3], "w")
def say(*a): print(*a, flush=True); print(*a, file=fo, flush=True)
@njit(cache=False)
def best(t, p, T, P, F, h, lo):
    top = 0; bf = 1.; bd = 0; bb = 0.; nb = h.shape[1]
    for f in F:
        for sign in (1, -1):
            for i in range(len(t)):
                for j in range(len(T)):
                    d = P[j] - p[i]
                    if d > 12 or d < -12: continue
                    b = int((T[j] - f * t[i] - lo) / .05)
                    for e in (0, 1):
                        if b - e < 0 or b - e >= nb: continue
                        h[d + 12, b - e] += sign
                        if sign == 1 and h[d + 12, b - e] > top: top = h[d + 12, b - e]; bf = f; bd = d; bb = lo + (b - e + 1) * .05
    return top, bf, bd, bb
def rows(v): o = [(k, q) for k, q in S[v].items() if len(q) >= 12 and len({s for _, s in q}) >= 3]; return sorted(o, key=lambda x: -len(x[1]))[:6]
def null(t, p, T, Q, h, lo, n): return np.array([best(t, rg.permutation(p), T, Q, F, h, lo)[0] for _ in range(n)])
for lab in ("forwards", "B reversed"):
    num = 0; first = []
    for a in sys.argv[1].split(","):
        for b in sys.argv[2].split(","):
            for kb, rb in rows(b):
                e = max(t for t, _ in rb); q = rb if lab == "forwards" else sorted((e - t, s) for t, s in rb); T = np.array([x[0] for x in q]); Q = np.array([x[1] for x in q]); lo = -68.; h = np.zeros((25, int((T.max() - lo) / BW) + 4), np.int32)
                for ka, ra in rows(a):
                    for s in range(0, 180, 40):
                        w = [(t - s, x) for t, x in ra if s <= t < s + 40]
                        if len(w) < 10 or len({x for _, x in w}) < 3: continue
                        t, p = np.array([x[0] for x in w]), np.array([x[1] for x in w]); num += 1; v = best(t, p, T, Q, F, h, lo); m = null(t, p, T, Q, h, lo, 50)
                        if v[0] > m.max(): first.append((a, ka, s, b, kb, len(w), v, t, p, T, Q, h, lo))
    say("%s: %s with %s: windows %d; above all 50 orders %d (chance %.1f)" % (lab, sys.argv[1], sys.argv[2], num, len(first), num / 51)); lead = 0
    for a, ka, s, b, kb, n, v, t, p, T, Q, h, lo in first:
        m = null(t, p, T, Q, h, lo, 1000); sh = (m >= v[0]).mean()
        if sh == 0: m = null(t, p, T, Q, h, lo, 20000); sh = (m >= v[0]).mean()
        if sh <= .002: ok = sh <= .05 / num; lead += ok; say("   %s %s %d s in %s %s: %d of %d notes, time x%.3f, step %+d, from %.1f s; as good %.5f (%d orders), highest %d%s" % (a, ka, s, b, kb, v[0], n, v[1], v[2], v[3], sh, len(m), m.max(), "  PASSES" if ok else ""))
    say("%s: windows that pass %d of %d" % (lab, lead, num))
