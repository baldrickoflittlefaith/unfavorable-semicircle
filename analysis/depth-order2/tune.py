"""Weights of the four parts, chosen on the 11 tuning joins only.  python -B tune.py SCORE2DIR EDGES FOLD EVENTS NET.npz PITCH.npz"""
import sys, itertools, numpy as np
D, E_, F_, V_, net, pit = sys.argv[1:7]; sys.argv = ["score2.py", E_, F_, V_, "none"]; sys.path.insert(0, D); import score2 as s2
tune = [(36, 45), (45, 51), (51, 52), (52, 95), (95, 26), (26, 71), (71, 48), (48, 6), (6, 1), (11, 47), (56, 64)]
z = lambda M: (M - M[~np.eye(100, dtype=bool)].mean())/M[~np.eye(100, dtype=bool)].std()
N_ = np.load(net)["S"]; P_ = np.load(pit)["S"]; PARTS = dict(net=z(N_), pitch=z(P_), hum=z(s2.hum(200, .1, .1)), rhythm=z(s2.rhythm()))
def balance(S, k=30):
    S = S.copy(); np.fill_diagonal(S, -1e9)
    for _ in range(k): S -= np.logaddexp.reduce(S, 1, keepdims=True); S -= np.logaddexp.reduce(S, 0, keepdims=True)
    return S
def ranks(S, p):      # ties count against the true sound
    o = []; S = S.copy(); np.fill_diagonal(S, -1e9); [o.append((int((S[a-1] >= S[a-1, b-1]).sum()), int((S[:, b-1] >= S[a-1, b-1]).sum()))) for a, b in p]; return o
mlr = lambda r: np.mean(np.log([q[0] for q in r]))
if __name__ == "__main__":
    for k, S in PARTS.items(): r = ranks(S, tune); print(f"{k:7s} alone | next, previous rank: {r} | mean log rank {mlr(r):.2f}")
    res = []
    for w in itertools.product((0, .5, 1, 2), repeat=4):
        if not any(w): continue
        S = sum(a*b for a, b in zip(w, PARTS.values()))
        for bal in (0, 1): r = ranks(balance(S) if bal else S, tune); res.append((mlr(r), w, bal, r))
    res.sort(key=lambda q: q[0]); print(len(res), "settings tried (weights of", list(PARTS), "; balanced or not)"); [print(f"{a:.3f}", *q) for a, *q in res[:8]]
