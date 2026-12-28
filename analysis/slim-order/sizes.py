"""LOCUS and STEM: how large are the faces, from brightness only? CHECKS.txt, SIZES.   nice PYTHON -B analysis/slim-order/sizes.py WORK > analysis/slim-order/sizes.txt"""
from locus import *
l = np.array([.299, .587, .114]); opp = [1, 2, 4, 7]
def prepare(G):
    M = [np.nanmean(g, 1) for g in G]; ls, Y = [], []
    for k, g in enumerate(G): R = turn(M[0], M[k])[0]; ls.append(R.T @ l); Y.append(g @ l)
    return np.array(ls), np.stack(Y)
def moment(ls, Y, w1, w2=None):
    """M with u'Mv = average of (u.d1)(v.d2); d = weighted sum of the six places"""
    w2 = w1 if w2 is None else w2; a, b = Y @ w1, Y @ w2; rows, rhs = [], []
    for i in range(len(Y)):
        for j in range(len(Y)):
            if i != j: rows.append(np.outer(ls[i], ls[j]).ravel()); rhs.append(np.nanmean(a[i] * b[j]))
    A, r = np.array(rows), np.array(rhs); m = np.linalg.lstsq(A, r, rcond=None)[0]; return m.reshape(3, 3), 1 - ((r - A @ m) ** 2).sum() / (r ** 2).sum()
def report(name, G):
    ls, Y = prepare(G); W4 = np.array([[1, 0, 0, 0, 0, 1], [0, 2, 0, 0, 0, 0], [0, 0, 1, 1, 0, 0], [0, 0, 0, 0, 2, 0]]) / 2; f = lambda w: moment(ls, Y, w); L = lambda w: np.sqrt(max(np.trace(f(w)[0]), 0)); c = W4
    x = np.trace(moment(ls, Y, c[0] - c[2], c[1] - c[3])[0]); p, q = L(c[0] - c[2]), L(c[1] - c[3]); print(f"{name}: root mean square in levels: diagonals 1-3 {p:.2f}, 2-4 {q:.2f}; sides {L(c[0]-c[1]):.2f} {L(c[1]-c[2]):.2f} {L(c[2]-c[3]):.2f} {L(c[3]-c[0]):.2f}; middles of the diagonals apart {L((c[0]+c[2]-c[1]-c[3])/2):.2f}; first to last {L(np.eye(6)[0]-np.eye(6)[5]):.2f}, places 3 to 4 {L(np.eye(6)[2]-np.eye(6)[3]):.2f} | average product of the diagonals / their sizes {x/(p*q):.2f} | explained {f(c[0]-c[2])[1]:.3f} {f(c[1]-c[3])[1]:.3f}", flush=True)
report("OUR TEST OUTLINE (made: diagonals 2.00, sides 1.41)", [groups(read(f"{W}/test-outline-{k}.webm")[0], 0) for k in range(8)])
G = [np.concatenate([groups(raw(f"series/locus-{2*k+e}"), 1) for e in (0, 1)]) for k in range(8)]
for k in opp: G[k] = G[k][:, [0, 4, 2, 3, 1, 5]]
report("LOCUS", G); n = len(G[0]); [report(f"LOCUS, half {h+1}", [g[h * n // 2:(h + 1) * n // 2] for g in G]) for h in (0, 1)]
