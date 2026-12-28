"""Reads the second package's 68-byte rows in BRILL 49999 and finds sizes and offsets of all rows at once from the rule offset[i+1] = offset[i] + size[i].
usage, from the project folder:  B49999=WORK W=10 chain.py [joined|forward|backward] [rows]     WORK as in analysis/brill49999-signal (a.f32, src.npy, first.npy)"""
import sys, os, numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, "analysis/brill49999-signal"); S = os.environ["B49999"] + "/"
from sym import *
import est
from scipy.fft import rfft, irfft, next_fast_len
KNOWN = {**{c: 255. for c in (1, 2, 3)}, **{c: 0. for c in (4, 5, 6, 7, 10, 11, 14, 15, 18, 19, 27, 31)}, **{c: 0. for c in range(32, 60)}}
def copy(nm):
    if nm == "joined": return np.load(S + "src.npy").astype(float)
    a = np.memmap(S + "a.f32", "<f4").reshape(-1, 2)[:, 1]; N = int(151 * sr)
    if nm == "forward": return np.array(a[:N], float)
    i = np.floor(1191.28791 * sr) - np.arange(N); return np.array(a[np.clip(i.astype(int), 0, len(a) - 1)], float)
F0 = int(np.load(S + "first.npy")) - 5.25
def feats(rows, r0=0): return taps((F0 + 68 * np.arange(r0, r0 + rows)[:, None] + np.arange(68)[None]).astype(float).ravel())[:, H - W:H + W + 1]
def learn(X, rows, extra=None, win=140, lam=.03):
    """reads every row with a filter learnt on the known places of the rows around it; extra = {place: values of all rows} once they are known"""
    V = np.zeros((rows, 68)); X = X.reshape(rows, 68, -1); K = {c: np.full(rows, x) for c, x in KNOWN.items()}; K.update(extra or {}); c = np.array(list(K)); Y = np.array([K[i] for i in c]).T
    for a in range(0, rows, 20):
        lo = max(0, min(a - win // 2, rows - win)); hi = min(rows, lo + win); A = X[lo:hi][:, c].reshape(-1, X.shape[2]); A = np.c_[A, np.ones(len(A))]; y = Y[lo:hi].ravel(); G = A.T @ A; m = len(G) - 1; G[:m, :m] += np.eye(m) * len(A) * lam ** 2 * .01; w = np.linalg.solve(G, A.T @ y); B = X[a:a + 20]; V[a:a + 20] = B @ w[:-1] + w[-1]
    return V
def like(o, sd): # log-likelihood of each byte value 0..255 for readings o
    d = (np.arange(256)[None] - o[:, None]) / sd; return np.log(.98 * np.exp(-.5 * d * d) / (sd * 2.5066) + .02 / 400)
NB = 1 << 21; NS = 1 << 16; L = next_fast_len(NB + NS)
def solve(V, sd, perm=None):
    """forward-backward; returns log-likelihood, best offset per row (marginal), its probability, best size"""
    n = len(V); p = np.arange(n) if perm is None else perm; b = {c: like(V[:, c], sd[c]) for c in (24, 25, 28, 29, 30)}; z = np.arange(NB); lo, mi, hi = z & 255, (z >> 8) & 255, z >> 16; s = np.arange(NS)
    E = lambda i: np.exp(b[28][i][lo] + b[29][i][mi] + b[30][i][hi] + 15).astype("f4"); Z = lambda i: rfft(np.exp(b[24][p[i]][s & 255] + b[25][p[i]][s >> 8] + 10).astype("f4"), L)
    f = E(0); ll = 0; F = [None] * n; q = f.sum(); ll += np.log(q); f /= q; F[0] = f
    for i in range(1, n):
        g = irfft(rfft(f, L) * Z(i - 1), L)[:NB]; np.maximum(g, 0, out=g); f = g * E(i); q = f.sum(); ll += np.log(q); f /= q; f[f < 1e-9] = 0
        if perm is None: j = np.flatnonzero(f); F[i] = (j, f[j])
    if perm is not None: return ll
    F[0] = (np.flatnonzero(F[0]), F[0][F[0] > 0]); o = np.zeros(n, int); P = np.zeros(n); h = np.ones(NB, "f4")
    for i in range(n - 1, -1, -1):
        j, u = F[i]; m = u * h[j]; m /= m.sum(); k = int(m.argmax()); o[i] = j[k]; P[i] = m[k]
        if i: t = h * E(i); t /= t.max(); g = irfft(rfft(t, L) * np.conj(Z(i - 1)), L)[:NB]; h = np.maximum(g, 0).astype("f4"); h /= h.max()
    return ll, o, P
if __name__ == "__main__":
    nm = sys.argv[1]; R = int(sys.argv[2]); est.x = copy(nm); X = feats(R); V = learn(X, R); zero = V[:, 32:60]; print(nm, "typical error on known zeros %.1f, on the 255s %.1f" % (zero.std(), (V[:, 1:4] - 255).std())); np.set_printoptions(linewidth=240)
    sd = {c: 28. for c in range(68)}; print(np.round(V[:6, :32]).astype(int)); print("place 26 (size, third byte) mean %.0f, over 60 in rows" % V[:, 26].mean(), np.flatnonzero(V[:, 26] > 60)[:20])
    for turn in range(3):
        ll, o, P = solve(V, sd); size = np.diff(o); ok = np.r_[(size >= 0) & (size < NS), False]; sz = np.r_[size, 0]
        res = {24: V[:-1, 24] - (sz[:-1] & 255), 25: V[:-1, 25] - (sz[:-1] >> 8 & 255), 28: V[:, 28] - (o & 255), 29: V[:, 29] - (o >> 8 & 255), 30: V[:, 30] - (o >> 16)}
        print(f"turn {turn}: log-likelihood {ll:.0f}; rows with probability over 0.9: {(P > .9).sum()} of {R}; rule kept {ok.sum()} of {R - 1}; median error by place", {c: round(float(np.median(abs(x))), 1) for c, x in res.items()}, "; first offsets", o[:6], "last", o[-3:], flush=True)
        good = P > .5; ex = {28: (o & 255).astype(float), 29: (o >> 8 & 255).astype(float), 30: (o >> 16).astype(float), 24: (sz & 255).astype(float), 25: (sz >> 8 & 255).astype(float)}
        if turn < 2: V = learn(X, R, ex); sd = {c: max(12., 1.4826 * float(np.median(abs(x)))) for c, x in res.items()}
    np.savez(S + f"chain_{nm}.npz", V=V, o=o, P=P, size=sz, ll=ll)
