"""PY features.py OUT K N: signs and band levels of every candidate and control, one file for each side. Sides that are alike (0.95 or more) are taken once (left)."""
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lib import *
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + "/"; OUT, K, N = sys.argv[1] + "/", int(sys.argv[2]), int(sys.argv[3]); os.makedirs(OUT, exist_ok=True)
L = [l.rstrip("\n").split("\t") for l in open(P + "analysis/hidden-pieces/sounds.tsv")]; L = [r for r in L if float(r[4]) >= 20 and "locus" not in r[0] and r[0] != "one-offs/root"]
L.append(["DEPTH-files", "mp3", "44100", "1", "232.5", "analysis/mnat-round3/DEPTH-files-in-order.mp3"]); L.sort(key=lambda r: float(r[4]))
for r in L[K::N]:
    n = r[0].replace("/", "~"); sr, ch = int(r[2]), int(r[3])
    if os.path.exists(OUT + n + ".npz"): continue
    f, p = decode(P + r[5], ch); o = [[] for _ in range(ch)]; C = np.zeros(3)
    while True:
        b = f.read(sr * 30 * 4 * ch)
        x = np.frombuffer(b[:len(b) // (4 * ch) * 4 * ch], "<f4").reshape(-1, ch)
        if not len(x): break
        for c in range(ch): o[c].append(signs(x[:, c], sr))
        if ch == 2: u, v = x[:, 0] - x[:, 0].mean(), x[:, 1] - x[:, 1].mean(); C += [float((u * v).sum()), float((u * u).sum()), float((v * v).sum())]
    p.wait(); same = ch == 2 and (C[1] * C[2] == 0 or C[0] / np.sqrt(C[1] * C[2]) >= .95); D = {}
    for c in range(1 if same else ch):
        D["R%d" % c], D["B%d" % c], D["O%d" % c] = [np.concatenate([q[i] for q in o[c]], 1 if i == 0 else 0) for i in range(3)]
    s = max(D["O%d" % c].sum() / 100 for c in range(1 if same else ch)); print(n, sr, ch, "alike" if same else "", "sound %.0f s" % s, flush=True)
    if s >= 20: np.savez_compressed(OUT + n + ".npz", **D)
