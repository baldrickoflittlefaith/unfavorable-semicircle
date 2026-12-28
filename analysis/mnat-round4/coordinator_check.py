"""coordinator_check.py STRANDS.pkl PUB.pkl : a second program. Every stretch of 32 values in every strand of BELT and RATE, compared by plain correlation
with all public box numbers and with as many invented numbers, forwards and backwards. No string limits, no fitted scale."""
import pickle, re, sys, numpy as np
rng = np.random.default_rng(1); st = pickle.load(open(sys.argv[1], "rb")); pub = pickle.load(open(sys.argv[2], "rb")); G = set()
for r in pub: G |= set(re.findall(rb"(?<![0-9A-F])[0-9A-F]{32}(?![0-9A-F])", bytes(r[1])))
G = sorted(G); hx = np.frombuffer(b"0123456789ABCDEF", "u1"); C = np.frombuffer(b"".join(G), "u1").reshape(-1, 32).astype("f4"); I = hx[rng.integers(0, 16, C.shape)].astype("f4")
z = lambda a: (a - a.mean(1, keepdims=True)) / (a.std(1, keepdims=True) + 1e-9) / 32 ** .5
W, at = [], []
for n, s in enumerate(st):
    m = np.nanmedian(s["M"], 0); p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); o = m[p::2]
    for a in range(len(o) - 31):
        h = o[a:a + 32]
        if np.isfinite(h).all() and h.std() > 1e-3: W.append(h); at.append((n, a))
W = z(np.array(W, "f4")); print("stretches", len(W), "| public numbers", len(G))
for name, w in (("forwards", W), ("backwards", W[:, ::-1])):
    for lab, c in (("public", C), ("invented", I)):
        cz = z(c); best = [];
        for k in range(0, len(w), 2000): r = w[k:k + 2000] @ cz.T; j = r.argmax(1); best += [(float(r[i, j[i]]), at[k + i], int(j[i])) for i in range(len(r))]
        best.sort(reverse=True); print(name, lab, *("\n   %.4f strand %d at %d %s" % (v, *q, G[j].decode() if lab == "public" else "") for v, q, j in best[:10]))
