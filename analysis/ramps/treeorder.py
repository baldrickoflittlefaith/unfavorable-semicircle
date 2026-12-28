"""In which box, and with which axis first, are the colours in tree (Z / Morton) order? Each axis gets its own low end, size and
direction; the score is the share of steps that go backwards at LEVELS levels (1 = shuffled, 0 = perfect).
Usage: treeorder.py NAME HOLD LEVELS FILE..."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from solid import *
import itertools
rng = np.random.default_rng(0)


def key(P, lo, size, order, lev):
    q = ((P - lo) / size * 2 ** lev).astype(int).clip(0, 2 ** lev - 1); k = np.zeros(len(P), np.int64)
    for b in range(lev - 1, -1, -1):
        for c in order: k = k << 1 | (q[:, c] >> b & 1)
    return k


def score(P, lo, size, order, lev):
    """Backward steps, as a share of what a shuffle of the same cells would give (so an empty box can't win)."""
    k = key(P, lo, size, order, lev); n = np.unique(k, return_counts=True)[1] / len(k); return (np.diff(k) < 0).mean() / max(.5 * (1 - (n ** 2).sum()), .3)


def fit(P, lev, tries=6):
    m = P[:len(P) // 12 * 12].reshape(-1, 12, 3); P = np.median(m, 1); P = P[::max(1, len(P) // 60000)]      # medians of 12 neighbours calm the video noise
    a, b = np.percentile(P, .1, 0), np.percentile(P, 99.9, 0); res = []
    for fl in itertools.product((1, -1), repeat=3):
        Q = P * fl
        for o in itertools.permutations(range(3)):
            res.append((score(Q, np.minimum(a * fl, b * fl), b - a, o, 2), fl, o))
    res.sort(key=lambda r: r[0]); out = []
    for s0, fl, o in res[:tries]:
        Q = P * fl; lo, size = np.minimum(a * fl, b * fl), b - a; best = score(Q, lo, size, o, lev)
        for sd in (.3, .1, .04, .02, .01, .005):
            for _ in range(120):
                l2, s2 = lo + rng.normal(0, sd, 3) * (b - a), size * (1 + rng.normal(0, sd, 3)); ok = (np.abs(l2 - np.minimum(a * fl, b * fl)) < .12 * (b - a)).all() and ((l2 + s2 > np.maximum(a * fl, b * fl) - .12 * (b - a)) & (s2 < 2.4 * (b - a))).all(); s = score(Q, l2, s2, o, lev) if ok else 9
                if s < best: best, lo, size = s, l2, s2
        out.append((round(float(best), 4), "".join(("-" if fl[c] < 0 else "+") + "RGB"[c] for c in o), lo.round(1).tolist(), size.round(1).tolist()))
    sh = P[rng.permutation(len(P))]; return sorted(out), float(score(sh, a, b - a, (0, 1, 2), lev)), (a.round(1).tolist(), b.round(1).tolist())


if __name__ == "__main__":
    P = held(sys.argv[4:], int(sys.argv[2])); r, c, box = fit(P, int(sys.argv[3])); print(sys.argv[1], len(P), "shuffled %.3f" % c, "box", box); [print("  ", *x) for x in r[:4]]
