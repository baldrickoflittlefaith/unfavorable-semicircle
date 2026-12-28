"""version.py CLASSES.pkl KIND NPZ:FROM:TO ... : which engine version wrote the sizes? The low bytes of the sizes of one kind of object against held packages of each version. Control: genuine runs of as many rows, given the same reading error, one package left out."""
import sys, pickle, numpy as np
C = pickle.load(open(sys.argv[1], "rb")); kind = sys.argv[2]; V = {"4.4": (382, 385), "4.5": (397, 401), "4.6": (407, 413), "4.7": (418, 434), "4.8": (437, 451), "4.9": (465, 473), "4.10": (482, 482)}; rng = np.random.default_rng(5); SD = 2.5
G = {v: [a[:, 4] for k, l in C.items() if k[0] == kind and lo <= k[1] <= hi for a in l] for v, (lo, hi) in V.items()}; d = (np.arange(256)+128) % 256-128; K = np.exp(-d**2/2/SD**2); K /= K.sum()
def hist(l):
    h = np.zeros(256)
    for s in l: h += np.bincount(s & 255, minlength=256)/len(s)**.5        # a large package counts less than its rows
    return h
H = {v: hist(l) for v, l in G.items()}; conv = lambda h: .9*np.real(np.fft.ifft(np.fft.fft(h/h.sum())*np.fft.fft(K)))+.1/256
P = {v: conv(h) for v, h in H.items() if h.sum() > 0 and len(G[v]) >= 8}; print("packages", {v: len(G[v]) for v in P}, "objects", {v: sum(map(len, G[v])) for v in P})
def ll(q, P): return {v: float(np.log(np.interp(np.r_[q % 256], np.arange(257), np.r_[p, p[0]])).sum()) for v, p in P.items()}
q = np.concatenate([np.load(a.split(":")[0])["O"][int(a.split(":")[1]):int(a.split(":")[2]), 0] for a in sys.argv[3:]]); L = ll(q, P); m = max(L.values()); print("rows", len(q), "log likelihood below the best:", {v: round(m-x, 1) for v, x in sorted(L.items(), key=lambda t: -t[1])}); 
for t in range(-6, 7, 2): L2 = ll(q+t, P); print("   all readings moved by %+d:" % t, round(max(L2.values())-m, 1), max(L2, key=L2.get))
right = {}; margin = []
for v in P:
    l = [s for s in G[v] if len(s) >= len(q)]; ok = n = 0
    for i in rng.permutation(len(l))[:12]:
        s = l[i]; a = rng.integers(0, len(s)-len(q)+1); z = (s[a:a+len(q)] & 255)+rng.normal(0, SD, len(q)); h = H[v]-hist([s]); Q = dict(P); Q[v] = conv(np.maximum(h, 0)+1e-9); r = ll(z, Q); b = max(r, key=r.get); ok += b == v; n += 1
    right[v] = (ok, n)
print("genuine runs of", len(q), "rows told rightly:", right)
