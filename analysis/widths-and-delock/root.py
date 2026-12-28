"""ROOT: rows, or points sorted in tree order? Same test as DUAL's (analysis/ramps/box.py): all 48 axis orders and directions, box =
the shape's own, score = share of random pairs standing in the wrong order (.5 shuffled, 0 perfect). Black flashes are left out."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0]); sys.path.insert(1, __file__.rpartition("/")[0] + "/../ramps")
import common as K, importlib.util
from common import *
import itertools
src = open(P + "/analysis/ramps/treeorder.py").read(); ns = {"np": np}; exec(src[src.index("def key("):src.index("def score(")], ns); key = ns["key"]
def rel(k, seed=1): r = np.random.default_rng(seed); i, j = np.sort(r.integers(0, len(k), (2, 400000)), 0); m = k[i] != k[j]; return float((k[i][m] > k[j][m]).mean())
a = raw601(ARCH + "♐ROOT.webm", "root"); N = len(a); black = a.max(1) < 14; print(N, "frames,", int(black.sum()), "black: one in %.2f" % (N / black.sum()))
e = np.diff(np.r_[0, black, 0]); st = np.where(e == 1)[0]; ln = np.where(e == -1)[0] - st; g = np.diff(np.where(black)[0])
print("black spells", len(st), "lengths", np.bincount(ln).tolist(), "| gap between black frames: mean %.1f, spread %.1f (equal for pure chance)" % (g.mean(), g.std()), "| gap below 64: %.3f (chance %.3f)" % ((g < 64).mean(), 1 - (1 - 1 / g.mean()) ** 63))
b = black.astype(float) - black.mean(); m = 2 ** 21; ac = np.fft.irfft(abs(np.fft.rfft(b, m)) ** 2, m)[1:N // 2]; ac = ac / (b @ b) * np.sqrt(N); o = np.argsort(-ac)[:3]; print("black flashes, likeness at shifts 1-%d: best" % (N // 2 - 1), [(int(i) + 1, round(float(ac[i]), 1)) for i in o], "spreads; chance best about %.1f" % np.sqrt(2 * np.log(N // 2)))
print("black at each place in the 6-frame rhythm:", np.bincount(np.where(black)[0] % 6, minlength=6).tolist())
c = a[~black]; dist = np.abs(np.diff(c, axis=0)).max(1); chg = np.where(dist > 3)[0]; idx = np.where(~black)[0]; print("steps of more than 3 levels:", len(chg), "at each place in the 6-frame rhythm:", np.bincount(idx[chg + 1] % 6, minlength=6).tolist())
p = np.median(c[:len(c) // 12 * 12].reshape(-1, 12, 3), 1); lo, hi = np.percentile(p, .1, 0), np.percentile(p, 99.9, 0); print("box", lo.round(1), hi.round(1)); R = []
for fl in itertools.product((1, -1), repeat=3):
    f = np.array(fl); l = np.minimum(lo * f, hi * f)
    for q in itertools.permutations(range(3)): R.append((rel(key(p * f, l, hi - lo, q, 4)), "".join("+-"[fl[x] < 0] + "RGB"[x] for x in q), fl, q))
R.sort(); print("48 orders, share of pairs in the wrong order: best", [(n, round(s, 4)) for s, n, _, _ in R[:5]], "middle %.3f worst %.3f" % (R[24][0], R[-1][0]))
def tune(s0, l, s, fl, q, seed=0, n=1500):
    r = np.random.default_rng(seed); f = np.array(fl); Q = p * f; b = s0
    for i in range(n):
        w = 10 * .997 ** i + .1; l2, s2 = l + r.normal(0, w, 3) * (r.random(3) < .5), s + r.normal(0, w, 3) * (r.random(3) < .5); v = rel(key(Q, l2, s2, q, 4)) if (s2 > 20).all() else 9
        if v < b: b, l, s = v, l2, s2
    return b, l, s
for s0, n, fl, q in R[:3]:
    f = np.array(fl); b, l, s = min((tune(s0, np.minimum(lo * f, hi * f), hi - lo, fl, q, k) for k in range(3)), key=lambda t: t[0]); print(n, "tuned box: %.4f" % b, "corner", (l * f).round(1), "size", s.round(1), "by depth", [round(rel(key(p * f, l, s, q, d)), 4) for d in range(1, 8)], flush=True)
sh = np.random.default_rng(0).permutation(p); f = np.array(R[0][2]); print("same test on shuffled colours: %.4f" % rel(key(sh * f, np.minimum(lo * f, hi * f), hi - lo, R[0][3], 4)))
