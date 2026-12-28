"""groups.py WORK : the alternating sounds (ratio <= 0.35), grouped: same recording = 200 values alike at 0.9, step for step, and under 0.7 for the piece read backwards. Numbers only."""
import sys, pickle, numpy as np
from scipy.fft import rfft, irfft, next_fast_len
W = sys.argv[1]; A = [x for x in pickle.load(open(f"{W}/all.pkl", "rb")) if x["ratio"] <= .35]; A.sort(key=lambda x: -len(x["v"])); L = 200; n = len(A)
lens = [len(x["v"]) for x in A]; st = np.cumsum([0]+[l+L for l in lens]); Y = np.concatenate([np.r_[(x["v"]-x["v"].mean())/x["v"].std(), np.zeros(L)] for x in A]); M = next_fast_len(len(Y)+L); F = rfft(Y, M)
c = np.cumsum(np.r_[0, Y]); q = np.cumsum(np.r_[0, Y*Y]); E = np.sqrt(np.maximum(q[L:]-q[:-L]-(c[L:]-c[:-L])**2/L, .1*L)); bad = np.zeros(len(E), bool)
for i in range(n): bad[max(0, st[i]+lens[i]-L+1):st[i+1]] = True
def best(t):
    t = t-t.mean(); s = irfft(F*np.conj(rfft(t, M)), M)[:len(E)]/E/np.linalg.norm(t); s[bad] = 0; r = np.maximum.reduceat(s, st[:-1]); return r, np.array([st[i]+int(s[st[i]:st[i+1]].argmax())-st[i] for i in range(n)])
G = list(range(n)); link = []; back = 0
def root(i):
    while G[i] != i: i = G[i]
    return i
for i in range(n):
    v = A[i]["v"]
    for o in sorted({20, (lens[i]-L)//2, lens[i]-L-20}):
        a, w = best(v[o:o+L]); b, _ = best(v[o:o+L][::-1])
        for j in np.flatnonzero(b >= .9): back += j != i
        for j in np.flatnonzero((a >= .9) & (b < .7)):
            if j != i: link.append((i, int(j), int(w[j])-o, float(a[j]))); G[root(i)] = root(j)
g = {}
for i in range(n): g.setdefault(root(i), []).append(i)
g = sorted(g.values(), key=lambda m: (-len(m), min(m))); print(n, "alternating sounds,", len(g), "recordings; links", len(link), "backwards", back)
for h, m in enumerate(g):
    j = min(m, key=lambda i: A[i]["ratio"]); x = A[j]; print(h, len(m), "sounds", ",".join(sorted({A[i]["track"] for i in m})), "| clearest", x["track"], x["side"], round(x["start"], 2), "n", lens[j], "ratio %.2f" % x["ratio"], "| longest", lens[m[0]])
pickle.dump((A, g, link), open(f"{W}/groups.pkl", "wb"))
