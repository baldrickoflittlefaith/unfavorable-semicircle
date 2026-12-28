"""TESTS A and C together. PY followup.py FEATURES joins.tsv > followup.txt: for every length that test A flagged as BLOCKS: does the sound repeat itself at that length (a loop or a beat), and does the undone text order fit?"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from order import *
H = {}
for l in open(sys.argv[2]):
    v = l.rstrip("\n").split("\t")
    if v[-1] == "BLOCKS":
        k = (v[0], v[1]); q = H.setdefault(k, [])
        same = [i for i in q if abs(i[1] / float(v[6]) - 1) < .002]
        if same: same[0][3].append(v[2]); same[0][0] = max(same[0][0], float(v[4]))
        else: q.append([float(v[4]), float(v[6]), float(v[7]), [v[2]], v[10]])
N = 4 * sum(len(q) for q in H.values()); print("lengths flagged", N // 4, "; tests of order", N, "; mark: tail above %.1f, played joins worse" % -np.log10(.01 / N))
def likeness(X, good, lag):
    a = int(np.floor(lag)); f = lag - a; m = min(len(X) - a - 1, len(X)); u = X[:m]; v = (1 - f) * X[a:a + m] + f * X[a + 1:a + 1 + m]; k = good[:m] & good[a:a + m] & good[a + 1:a + 1 + m]
    return float((u[k] * v[k]).sum() / np.sqrt((u[k] ** 2).sum() * (v[k] ** 2).sum()))
for (n, side), q in H.items():
    B = np.load(sys.argv[1] + "/" + n + ".npz")["B" + str("LR".index(side))]; good = ~np.isnan(B).any(1); X = np.where(good[:, None], B, 0); X = (X - X[good].mean(0)) / (X[good].std(0) + 1e-3) * good[:, None]; C, ok = prepare(B); on = np.flatnonzero(good); T = (on[-1] + 1)
    for s, L, ph, signs_, span in q:
        lags = L * 4 * np.linspace(.6, 1.4, 41); r = np.array([likeness(X, good, x) for x in lags]); here = likeness(X, good, L * 4); rk = 1 + int((r > here + 1e-9).sum())
        st = ph * 4; st -= np.floor((st - on[0] + 1.2) / (L * 4)) * L * 4; st = max(st, 0); n2 = int(np.ceil((T - st) / (L * 4) - .05)); o = []
        for first in (0, 1):
            for w in (1, 4):
                if n2 > 10: u, m, p, mp = test(C, ok, st, L * 4, n2, first, np.random.default_rng(1), w=w, T=T - st); o.append(f"from {first}, {w / 4:g} s: tail {gamma_tail(u, m):.1f} (played {gamma_tail(p, mp):.1f}), {m} joins")
        print(f"{n} {side}\t{L:.4f} s\t{n2} blocks\tscore {s:.0f} by {', '.join(signs_)}\tlikeness one block later {here:.2f}, rank {rk} of 41 distances (middle {np.median(r):.2f})\t{'; '.join(o) or 'ten blocks or fewer'}", flush=True)
