"""The unit of time of each soundtrack.   python -B tempo.py NOTES.tsv ...   For windows of 10 s: the unit from 0.30 to 0.62 s on which the note starts lie best; coherence 1 = every start on the grid; share of 200 orders with the gaps mixed that do as well"""
import sys, csv, numpy as np
rg = np.random.default_rng(1); U = 1 / np.arange(1 / .62, 1 / .30, .004)
def starts(f, need=2.): t = sorted(float(r["seconds"]) for r in csv.DictReader(open(f), delimiter="\t") if float(r["times_backwards"]) >= need); o = []; [o.append(x) for x in t if not o or x - o[-1] > .03]; return np.array(o)
def coh(t): return np.abs(np.exp(2j * np.pi * t[None] / U[:, None]).mean(1))
if __name__ == "__main__":
    for f in sys.argv[1:]:
        T = starts(f); print(f.split("/")[-1], "starts", len(T))
        for a in range(0, int(T.max()), 10):
            t = T[(T >= a) & (T < a + 10)]
            if len(t) < 8: print("  %3d s: too few" % a); continue
            c = coh(t); i = c.argmax(); m = np.array([coh(np.cumsum(rg.permutation(np.diff(t, prepend=t[0] - .1)))).max() for _ in range(200)]); print("  %3d s: %2d starts, unit %.4f, coherence %.2f, mixed as good %.3f | half %.2f third %.2f quarter %.2f" % (a, len(t), U[i], c[i], (m >= c[i]).mean(), *[abs(np.exp(2j * np.pi * t / (U[i] / k)).mean()) for k in (2, 3, 4)]))
