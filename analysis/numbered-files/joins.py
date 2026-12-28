"""TEST A. PY joins.py FEATURES K N [NAMES TO LEAVE OUT] > joins-K.tsv: joins at equal distances, block lengths 1 to 600 s. One row for each soundtrack, side and sign: the best stretch, against 5 sets with every event moved at random by up to 1 s."""
import sys, os, glob, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lib import *
NAME = ("click", "level", "spectrum", "gap"); g = np.random.default_rng(1)
def one(t, T, lo, hi):
    if T >= 400000 and lo >= 60:                                                      # long stretches: blocks of a minute or more in steps of 50 ms
        q = one(np.unique(t // 5), T / 5, lo / 5, hi / 5); return None if q is None else (q[0], q[1] * 5, q[2] * 5, q[3], q[4])
    L = lengths(T, lo * 100, hi * 100)
    if len(t) < 5 or not len(L): return None
    c, p = fold(t, L); K = np.ceil(T / L); s = tail(c, K, min(1, 2 * len(t) / T)); j = int(s.argmax()); return s[j], L[j], p[j], c[j], K[j]
def shuffled(t, T): return np.clip(np.round(t + g.uniform(-100, 100, len(t))), 0, T - 1)   # each event moved by up to 1 s either way
def look(R, share, size, lo, hi, shuffles=5):
    """best stretch of one sign; and the highest score of the shuffled sets in every stretch"""
    best = None; top = 0.; S = []
    for a in range(0, max(1, R.shape[0] - size // 2), size):
        r = R[a:a + size] if a + 1.5 * size <= len(R) else R[a:]; t = np.flatnonzero(r <= share).astype(float); q = one(t, len(r), lo, hi)
        if q is not None:
            S.append((t, len(r)))
            if best is None or q[0] > best[0]: best = q + (a, len(r), t)
    if best is not None and best[0] >= 13:                       # below 13 the mark cannot be met, and the shuffled sets are not needed
        for t, n in S:
            for _ in range(shuffles if len(S) < 5 else 1): top = max(top, one(shuffled(t, n), n, lo, hi)[0])
    else: top = float("nan")
    return best, top
def shape(q):
    """rivals: number of separate phases with half the score; the highest share of blocks with an event at L/2 ... L/8, against that at L"""
    s, L, p, c, K, a, T, t = q; b = (t % L).astype(int); C = np.bincount(b, minlength=int(L) + 2); C = C[:-1] + C[1:]; sc = tail(C, np.full(len(C), K), min(1, 2 * len(t) / T)); k = np.flatnonzero(sc >= s / 2); near = lambda d: np.minimum(d, L - d)
    n = 0; last = []
    for i in k[np.argsort(-sc[k])]:
        if all(near(abs(i - j)) > 5 for j in last): last.append(i)
    sub = 0.
    for m in range(2, 9):
        l = L / m; h = np.bincount((t % l).astype(int), minlength=int(l) + 2); sub = max(sub, (h[:-1] + h[1:]).max() / (T / l))
    return len(last), sub / (c / K)
def show(name, R, out, shuffles=5):
    for i in range(4):
        for share, size, lo, hi in ((.003, 150000, 1, 60), (.001, 900000, 60, 600)):
            q, top = look(R[i], share, size, lo, hi, shuffles)
            if q is None: continue
            f, sub = shape(q); hit = q[0] >= 13 and q[0] > 1.25 * top; blocks = hit and f <= 3 and sub < .9
            out(f"{name}\t{NAME[i]}\t{lo}-{hi}\t{q[0]:.1f}\t{top:.1f}\t{q[1] / 100:.4f}\t{(q[5] + q[2]) / 100:.2f}\t{int(q[3])}\t{int(q[4])}\t{q[5] / 100:.0f}-{(q[5] + q[6]) / 100:.0f}\t{f}\t{sub:.2f}\t{'BLOCKS' if blocks else 'rhythm' if hit else ''}")
def quiet(R, O):
    """no events in silence: click, level and spectrum only where there is sound, gaps only within half a second of it"""
    near = np.convolve(O, np.ones(101), "same") > .5; R = R.copy(); R[:3, ~O] = 1; R[3, ~near] = 1; return R
if __name__ == "__main__":
    SKIP = sys.argv[4].split(",") if len(sys.argv) > 4 else []; F = [f for f in sorted(glob.glob(sys.argv[1] + "/*.npz"), key=os.path.getsize) if os.path.basename(f)[:-4] not in SKIP][int(sys.argv[2])::int(sys.argv[3])]
    for f in F:
        z = np.load(f); n = os.path.basename(f)[:-4]
        for c in range(2):
            if "R%d" % c in z.files and z["O%d" % c].sum() >= 2000:
                on = np.flatnonzero(z["O%d" % c]); R = quiet(z["R%d" % c], z["O%d" % c])[:, :on[-1] + 100]; show(n + "\t" + "LR"[c], R, lambda s: print(s, flush=True))
