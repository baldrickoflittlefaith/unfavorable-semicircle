"""The gate G1 to G4 and the use of F1 on the made lists.  PYTHON -B gate.py WORK > gate.txt"""
import sys, pathlib, numpy as np; W = sys.argv[1]; N = ("H1", "H2", "H3", "N1", "N2", "N3"); R = {}
def f1(z):
    k = z["p"] & (z["a"] >= 0); x, c = z["x"][k] > .5, z["a"][k] == 1; g = np.random.default_rng(1); e = [(g.permutation(x) == c).mean() for _ in range(1000)]; return (x == c).mean(), np.mean(e), np.percentile(e, 95), k.sum()
def line(lab, a, t):
    d = a >= 0; ok = (a == t)[d]; one = max(t[d].mean(), 1 - t[d].mean()); q = dict(n=len(a), dec=d.mean(), right=ok.mean(), one=one, se=np.sqrt(ok.mean() * (1 - ok.mean()) / d.sum()), wp=(a == 1)[d & ~t].mean(), wa=(a == 0)[d & t].mean())
    print("%-14s %3d pieces, %3d decided (%.3f), %3d right (%.3f) | one answer for all: %.3f | wrong 'present' %d of %d absent (%.3f), wrong 'absent' %d of %d present (%.3f)" % (lab, len(a), d.sum(), q["dec"], ok.sum(), q["right"], one, ((a == 1) & d & ~t).sum(), (d & ~t).sum(), q["wp"], ((a == 0) & t).sum(), (d & t).sum(), q["wa"])); return q
if __name__ == "__main__":
    for n in N: z = np.load(f"{W}/{n}-result.npz"); R[n] = z["a"][z["p"]], z["t"][z["p"]] >= .5; line(n, *R[n])
    j = lambda S: [np.concatenate(x) for x in zip(*(R[n] for n in S))]; h, o, a = line("half lists", *j(N[:3])), line("none lists", *j(N[3:])), line("all six", *j(N))
    G = {"G1 decided at least 0.80 in both groups": min(h["dec"], o["dec"]) >= .8, "G2 right at least 0.90, and 0.85 in both groups": a["right"] >= .9 and min(h["right"], o["right"]) >= .85, "G3 wrong present and wrong absent at most 0.15": max(a["wp"], a["wa"]) <= .15, "G4 more than two standard errors above one answer in both groups": all(q["right"] - 2 * q["se"] > q["one"] for q in (h, o))}
    for k, v in G.items(): print(k + ":", "met" if v else "NOT MET")
    k = 0
    for n in N: v = f1(np.load(f"{W}/{n}-result.npz")); k += v[0] > v[2]; print("F1 on %s: numbers and colors agree for %.3f of %d; answers exchanged: mean %.3f, 95%% below %.3f" % (n, v[0], v[3], v[1], v[2]))
    print("F1 met in %d of 6 made lists (5 needed for the check to say something)" % k); print("GATE", "MET" if all(G.values()) else "NOT MET: FEND is not judged")
    if all(G.values()): pathlib.Path(f"{W}/gate-met").touch()
