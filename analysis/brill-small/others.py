"""The same rule for the other flat pictures.  python3 -B analysis/brill-small/others.py > analysis/brill-small/others.tsv   (with the word "first": the first rule, others-first-rule.tsv)"""
import sys; sys.path[:0] = ["analysis/brill-small", "analysis/copied-parts"]
from model import *; from pics import load
LONG = 40 if "first" in sys.argv else 12; rng = np.random.default_rng(6); print("picture\taxis\tside\tperiod\tstrength\trandom orders\thalves\tapart\tverdict\tsource if blocks of 4\tof 8")
for name, (F, ok, d) in load().items():
    for ax, A, K in (("columns", F, ok), ("rows", F.T, ok.T)):
        n = A.shape[1]; A = np.nan_to_num(A); q = K[:, 1:] & K[:, :-1]; c = q.sum(0)
        if n < 60: continue
        s = ((np.abs(np.diff(A, axis=1)) > 12) & q).sum(0) / np.maximum(c, 1); good = c >= .1 * np.median(c[c > 0]) if (c > 0).any() else c > 0
        if good.mean() < .6: print(name, ax, n, "", "", "", "", "", "not testable: too few shown neighbours", "", "", sep="\t"); continue
        s[~good] = s[good].mean(); v = clean(s, False)[0]; v[~good] = 0; v /= np.sqrt((v ** 2).sum()) + 1e-12; t = np.arange(len(v)) + 1; fr = np.arange(1 / LONG, 1 / 2.1, .1 / n); E = np.exp(-2j * np.pi * np.outer(fr, t)); z = abs(E @ v)
        top = max(abs(E @ rng.permutation(v)).max() for _ in range(500)); i = int(z.argmax()); f2 = np.linspace(fr[i] - .5 / n, fr[i] + .5 / n, 201); f = f2[abs(np.exp(-2j * np.pi * np.outer(f2, t)) @ v).argmax()]; p = 1 / f; e = np.exp(-2j * np.pi * f * t) * v; m = len(v) // 2
        h = e[:m].sum() / np.sqrt((v[:m] ** 2).sum()), e[m:].sum() / np.sqrt((v[m:] ** 2).sum()); apart = abs(np.degrees(np.angle(h[0] / h[1]))); found = z[i] > top and min(abs(h[0]), abs(h[1])) >= 3 and apart < 60
        whole = min(abs(p * k / round(p * k) - 1) for k in (1, 2, 3)) < .003 if LONG == 40 else abs(f - 1 / round(p)) < .15 / n; print(name, ax, n, "%.3f" % p, "%.1f" % z[i], "%.1f" % top, "%.1f %.1f" % (abs(h[0]), abs(h[1])), "%.0f" % apart, "-" if not found else "whole number: hatching or own blocks" if whole else "FOUND", *(("%.1f" % (n * b / p) if found and not whole else "") for b in (4, 8)), sep="\t", flush=True)
print("UPRIGHT\tboth\t\t\t\t\t\t\tnot testable: 362 colours in all\t\t")
