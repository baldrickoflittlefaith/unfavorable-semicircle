"""PY signs_again.py FEATURES OUT K N: the four signs of test A for every soundtrack in FEATURES, without the marks that our own pieces of 30 s left (see CHECKS.txt)."""
import sys, os, glob, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lib import *
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + "/"; F, OUT, K, N = sys.argv[1] + "/", sys.argv[2] + "/", int(sys.argv[3]), int(sys.argv[4]); os.makedirs(OUT, exist_ok=True)
J = {r[0].replace("/", "~"): r for r in (l.rstrip("\n").split("\t") for l in open(P + "analysis/hidden-pieces/sounds.tsv"))}; J["DEPTH-files"] = ["", "", "44100", "1", "", "analysis/mnat-round3/DEPTH-files-in-order.mp3"]; SKIP = ("series~moth-5", "series~moth-47", "series~moth-55", "series~dual-9")
for f in sorted(glob.glob(F + "*.npz"), key=os.path.getsize)[K::N]:
    n = os.path.basename(f)[:-4]
    if n in SKIP or os.path.exists(OUT + n + ".npz"): continue
    r = J[n]; sr, ch = int(r[2]), int(r[3]); D = {}
    for c in range(2):
        if "R%d" % c not in np.load(f).files: continue
        s, p = decode(P + r[5], ch)
        def read(k): b = s.read(k * 4 * ch); return np.frombuffer(b[:len(b) // (4 * ch) * 4 * ch], "<f4").reshape(-1, ch)[:, c]
        q = list(piecewise(read, sr)); p.wait(); D["R%d" % c] = np.concatenate([x[0] for x in q], 1); D["O%d" % c] = np.concatenate([x[1] for x in q])
    np.savez_compressed(OUT + n + ".npz", **D); print(n, flush=True)
