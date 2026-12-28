"""python codes.py [N] : check 5, codes with a published table."""
import sys, numpy as np; sys.path.insert(0, "analysis/harvest-marks")
from common import *
from tables import *
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000; rng = np.random.default_rng(5); TXT = books(); LP = pairs(TXT)
def variants(X):
    D = (X[:, 1:] != X[:, :-1]).astype(np.int8)
    for a, an in ((X, "marks"), (D, "changes")):
        for b, bn in ((a, ""), (a[:, ::-1], " backwards")):
            for c, cn in ((b, ""), (1 - b, " swapped")): yield an + bn + cn, c
def values(c, n):
    v = np.zeros((len(c), c.shape[1] - n + 1), np.int64)
    for j in range(n): v = v * 2 + c[:, j:j + v.shape[1]]
    return v
def fixed(X):
    """score of every reading: dict name -> (rows of X) x starts, whole row and best 100 marks"""
    O = {}
    for vn, c in variants(X):
        for code, (n, _) in CODE.items():
            v0 = values(c, n)
            for order in (1, -1):
                t = TAB[code] if order == 1 else TAB[code][[int(format(i, f"0{n}b")[::-1], 2) for i in range(1 << n)]]
                sy = t[v0].astype(np.int64); raw = v0 if order == 1 else np.array([int(format(i, f"0{n}b")[::-1], 2) for i in range(1 << n)])[v0]
                for gap in (0, 1, 2):
                    st = n + gap; s2 = sy
                    if code == "ITA2":                                  # the shift signs change letters to figures
                        m = sy.shape[1] // st; r = raw[:, :m * st].reshape(len(X), m, st); k = np.arange(m)[None, :, None]
                        f = np.maximum.accumulate(np.where(r == 27, k, -1), 1); l = np.maximum.accumulate(np.where(r == 31, k, -1), 1); q = np.where((f > l) & (sy[:, :m * st].reshape(r.shape) < 26), 27, sy[:, :m * st].reshape(r.shape)); s2 = q.reshape(len(X), -1)
                    p = LP[s2[:, :-st], s2[:, st:]]; m = p.shape[1] // st; p = p[:, :m * st].reshape(len(X), m, st); w = int(np.ceil(100 / st)) - 1; cs = np.concatenate([np.zeros((len(X), 1, st), np.float32), p.cumsum(1)], 1)
                    nm = f"{code}, {vn}, order {order}, gap {gap}"; O[nm + ", whole"] = p.mean(1); O[nm + ", 100 marks"] = (cs[:, w:] - cs[:, :-w]).max(1) / w
    return O
def seqscore(x, w):
    if len(x) < w + 1: return -9., -9.
    p = LP[x[:-1], x[1:]]; c = np.r_[0, p.cumsum()]; return float(p.mean()), float((c[w:] - c[:-w]).max() / w)
VI = {v: (26 if k == " " else AZ.index(k)) for k, v in VARI.items()}; MI = {v: AZ.index(k) for k, v in MORSE.items()}
def loose(X):
    """Varicode, Morse, run lengths"""
    O = {}
    for vn, c in variants(X):
        R = [("".join(map(str, r.tolist()))) for r in c]; S = []
        for s in R: S.append(seqscore(np.array([VI.get(g, 27) for g in s.replace("00", " ").replace(" 0", " ").split()] or [27]), 13))
        O["Varicode, " + vn + ", whole"], O["Varicode, " + vn + ", 100 marks"] = np.array(S).T[:, :, None]
        if vn.startswith("changes"): continue
        for u in (1, 2, 3, 4):
            S = []
            for r in c:
                q = runs(r); on = r[0]; o = ""
                for i, l in enumerate(q): o += ("." if l < 2 * u else "-") if (i % 2 == 0) == bool(on) else ("" if l < 2 * u else " " if l < 5 * u else " / ")
                S.append(seqscore(np.array([26 if g == "/" else MI.get(g, 27) for g in o.split()] or [27]), max(4, 11 // u)))
            O[f"Morse unit {u}, " + vn + ", whole"], O[f"Morse unit {u}, " + vn + ", 100 marks"] = np.array(S).T[:, :, None]
        if "swapped" not in vn:
            for a, an in ((0, "all"), (1, "every other, from 1st"), (2, "every other, from 2nd")):
                S = [seqscore(np.minimum((lambda q: q if a == 0 else q[a - 1::2])(runs(r)) - 1, 27).astype(int), 25 if a == 0 else 13) for r in c]; O[f"run lengths {an}, " + vn + ", whole"], O[f"run lengths {an}, " + vn + ", 100 marks"] = np.array(S).T[:, :, None]
    return O
def allscores(X): return fixed(X) | loose(X)
class Judge:
    def __init__(s, X):
        O = allscores(X); s.k = list(O); s.mu = {k: O[k].mean() for k in s.k}; s.sd = {k: max(O[k].std(), .05) for k in s.k}; s.n = sum(O[k].shape[1] for k in s.k); s.sh = s.z(O).max(1)
    def z(s, O): return np.stack([((O[k] - s.mu[k]) / s.sd[k]).max(1) for k in s.k], 1)
    def top(s, X):
        z = s.z(allscores(X)); return z.max(1), [s.k[i] for i in z.argmax(1)]
if __name__ == "__main__":
    B = np.stack([shufB(H, rng) for _ in range(N)]); J = Judge(B); m, w = J.top(H[None]); print(J.n, "readings of each row, scores counted once for the whole row and once for the best 100 marks")
    print("H: best %.2f units (%s) | %d shuffles B: middle %.2f, 95%% %.2f, highest %.2f; as high as H: %d | to count, a reading needs %.2f" % (m[0], w[0], N, np.median(J.sh), np.percentile(J.sh, 95), J.sh.max(), (J.sh >= m[0]).sum(), J.sh.max() + 1))
    Z = J.z(allscores(H[None]))[0]; ZB = J.z(allscores(B)); print("\nby code: H's best, the shuffles' middle and highest, shuffles as high")
    for c in list(CODE) + ["Varicode", "Morse", "run lengths"]: i = [j for j, k in enumerate(J.k) if k.startswith(c)]; q = ZB[:, i].max(1); print("  %-14s %.2f | %.2f %.2f | %d" % (c, Z[i].max(), np.median(q), q.max(), (q >= Z[i].max()).sum()))
    # UTF-16: a letter needs one byte of eight zeros
    def utf(X):
        b = np.zeros(len(X))
        for vn, c in variants(X):
            v = values(c, 8); z = v == 0; l = TAB["ASCII 8"][v] < 27; l2 = TAB["ASCII 8"][[int(format(i, "08b")[::-1], 2) for i in range(256)]][v] < 27
            for a, bb in ((z, l), (l, z), (z, l2), (l2, z)):
                g = a[:, :-8] & bb[:, 8:]
                for s in range(16): b = np.maximum(b, g[:, s::16].sum(1))
        return b
    u = utf(B); print("  UTF-16: most letters in one reading of 42 or 43: H %d; shuffles: middle %d, highest %d" % (utf(H[None])[0], np.median(u), u.max()))
    q = runs(H); on, off = q[::2], q[1::2]
    print("  Morse timing: share of runs that are exactly 1 or 3 units (on) and 1, 3 or 7 (off); true Morse gives 1.00:", " ".join("unit %d: %.2f or, swapped, %.2f" % (n, (np.isin(on, [n, 3 * n]).sum() + np.isin(off, [n, 3 * n, 7 * n]).sum()) / len(q), (np.isin(off, [n, 3 * n]).sum() + np.isin(on, [n, 3 * n, 7 * n]).sum()) / len(q)) for n in (1, 2, 3, 4)))
    print("\nplanted: texts from the books, found out of 20 (over the highest shuffle by 1.0) when they fill 40% and 100% of the row")
    for c in list(CODE) + ["Varicode", "Morse, unit 1"]:
        r = []
        for part in (280, 700):
            X = []
            for _ in range(20):
                i = rng.integers(len(TXT) - 2000); t = TXT[TXT.index(" ", i) + 1:][:400]; b = write("".join(x for x in t if x.isalpha() or x == " "), c)[:part]; x = shufB(H, rng); p = rng.integers(700 - len(b) + 1); x[p:p + len(b)] = b; X.append(x)
            r.append(int((J.top(np.stack(X))[0] > J.sh.max() + 1).sum()))
        print("  %-14s %2d %2d" % (c, *r))
    # folded
    def fold(X):
        x = X - X.mean(1, keepdims=True); return np.stack([(x[:, w:] * x[:, :-w]).sum(1) / np.sqrt((x[:, w:] ** 2).sum(1) * (x[:, :-w] ** 2).sum(1)) for w in range(5, 141)], 1)
    f = fold(H[None])[0]; g = fold(B).max(1); print("\nfolded to widths 5 to 140, likeness of neighbouring rows: best", [(int(i) + 5, round(float(f[i]), 3)) for i in f.argsort()[::-1][:6]], "| shuffles, best width: middle %.3f, highest %.3f; as high as H: %d" % (np.median(g), g.max(), (g >= f.max()).sum()))
    print("  every width from 5:", " ".join("%.2f" % v for v in f))
